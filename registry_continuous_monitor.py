
import winreg
import time
import json
from pathlib import Path
from datetime import datetime

MONITOR_KEYS = [
    ("HKCU", winreg.HKEY_CURRENT_USER,
     r"Software\Microsoft\Windows\CurrentVersion\Run"),

    ("HKCU", winreg.HKEY_CURRENT_USER,
     r"Software\Microsoft\Windows\CurrentVersion\RunOnce"),

    ("HKLM", winreg.HKEY_LOCAL_MACHINE,
     r"Software\Microsoft\Windows\CurrentVersion\Run"),

    ("HKLM", winreg.HKEY_LOCAL_MACHINE,
     r"Software\Microsoft\Windows\CurrentVersion\RunOnce"),

    ("HKCU", winreg.HKEY_CURRENT_USER,
     r"Software\RegistryMonitorDemo")
]

INTERVAL = 30

OPTIONAL_PATHS = [
    r"Software\RegistryMonitorDemo"
]


def read_registry():
    snapshot = {}
    failed_keys = []

    for hive_name, root, path in MONITOR_KEYS:

        key_name = hive_name + "\\" + path

        try:
            with winreg.OpenKey(
                root, path, 0, winreg.KEY_READ
            ) as key:

                index = 0

                while True:
                    try:
                        name, value, value_type = winreg.EnumValue(
                            key, index
                        )

                        entry_id = key_name + "\\" + name

                        snapshot[entry_id] = {
                            "value": str(value),
                            "type": value_type
                        }

                        index += 1

                    except OSError as error:

                        if getattr(error, "winerror", None) == 259:
                            break

                        print(
                            "Value enumeration error:",
                            key_name,
                            error
                        )

                        failed_keys.append(key_name)
                        break

        except FileNotFoundError:

            if path in OPTIONAL_PATHS:
                continue

            print("Registry key not found:", key_name)
            failed_keys.append(key_name)

        except PermissionError:
            print("Permission denied:", key_name)
            failed_keys.append(key_name)

        except OSError as error:
            print("Registry read error:", key_name, error)
            failed_keys.append(key_name)

    return snapshot, failed_keys


def compare_snapshots(old, new):
    changes = []

    for entry in new:

        if entry not in old:
            changes.append({
                "change": "ADD",
                "entry": entry,
                "new_value": new[entry]["value"],
                "new_type": new[entry]["type"]
            })

        elif old[entry] != new[entry]:
            changes.append({
                "change": "MODIFY",
                "entry": entry,
                "old_value": old[entry]["value"],
                "new_value": new[entry]["value"],
                "old_type": old[entry]["type"],
                "new_type": new[entry]["type"]
            })

    for entry in old:

        if entry not in new:
            changes.append({
                "change": "DELETE",
                "entry": entry,
                "old_value": old[entry]["value"],
                "old_type": old[entry]["type"]
            })

    return changes


def save_changes(changes, reports_folder):

    log_file = reports_folder / "continuous_monitor.jsonl"

    with open(
        log_file, "a", encoding="utf-8"
    ) as file:

        for change in changes:

            record = {
                "timestamp": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                **change
            }

            file.write(json.dumps(record) + "\n")


def main():

    project_folder = Path(__file__).resolve().parent.parent
    reports_folder = project_folder / "reports"

    reports_folder.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("CONTINUOUS REGISTRY MONITOR")
    print("=" * 60)

    previous, previous_failed = read_registry()

    if previous_failed:
        print("\nInitial scan incomplete.")
        print("Monitoring cannot start.")
        print("Failed registry keys:", previous_failed)
        return

    print("Initial registry snapshot captured successfully.")
    print("Monitoring interval:", INTERVAL, "seconds")
    print("Press Ctrl + C to stop monitoring.")
    print("=" * 60)

    try:

        while True:

            time.sleep(INTERVAL)

            current, failed_keys = read_registry()

            if failed_keys:
                print("\nScan incomplete.")
                print("Changes not compared.")
                print("Failed registry keys:", failed_keys)
                continue

            changes = compare_snapshots(
                previous, current
            )

            print(
                "\nScan time:",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            )

            if changes:

                for change in changes:
                    print(
                        change["change"],
                        "-",
                        change["entry"]
                    )

                save_changes(changes, reports_folder)

                print(
                    "Changes saved to continuous_monitor.jsonl"
                )

            else:
                print("No registry changes detected.")

            previous = current

    except KeyboardInterrupt:

        print("\nMonitoring stopped by user.")
        print("Continuous monitoring session completed.")


if __name__ == "__main__":
    main()
