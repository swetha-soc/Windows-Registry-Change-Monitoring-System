
import winreg
import json
from pathlib import Path
from datetime import datetime

TEST_PATH = r"Software\RegistryMonitorDemo"


def read_registry():
    entries = {}

    try:
        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            TEST_PATH,
            0,
            winreg.KEY_READ
        ) as key:

            index = 0

            while True:
                try:
                    name, value, value_type = winreg.EnumValue(
                        key, index
                    )

                    entries[name] = str(value)
                    index += 1

                except OSError as error:

                    if getattr(error, "winerror", None) == 259:
                        break

                    raise

        return entries

    except OSError as error:
        print("Registry reading failed:", error)
        return None


def detect_changes():

    project_folder = Path(__file__).resolve().parent.parent
    reports_folder = project_folder / "reports"

    baseline_file = reports_folder / "test_baseline.json"
    report_file = reports_folder / "test_change_report.json"

    if not baseline_file.exists():
        print("Test baseline not found.")
        return

    try:

        with open(
            baseline_file, "r", encoding="utf-8"
        ) as file:
            baseline = json.load(file)

        if not isinstance(baseline, dict):
            print("Invalid test baseline format.")
            return

        registry_data = baseline.get("registry_data")

        if not isinstance(registry_data, list):
            print("Invalid registry data in test baseline.")
            return

        old_entries = {}
        test_path_found = False

        for item in registry_data:

            if not isinstance(item, dict):
                continue

            if (
                item.get("location") == "HKCU"
                and item.get("path") == TEST_PATH
            ):

                test_path_found = True

                for entry in item.get("entries", []):

                    if not isinstance(entry, dict):
                        continue

                    old_entries[entry["name"]] = str(
                        entry["value"]
                    )

                break

        if not test_path_found:
            print("Test registry path not found in baseline.")
            print("Comparison stopped.")
            return

        new_entries = read_registry()

        if new_entries is None:
            print("Comparison stopped.")
            return

        changes = []

        # Detect added and modified entries
        for name, value in new_entries.items():

            if name not in old_entries:
                change_type = "ADDED"
                old_value = None

            elif old_entries[name] != value:
                change_type = "MODIFIED"
                old_value = old_entries[name]

            else:
                continue

            changes.append({
                "timestamp": datetime.now().isoformat(
                    timespec="seconds"
                ),
                "registry_path": "HKCU\\" + TEST_PATH,
                "value_name": name,
                "change_type": change_type,
                "old_value": old_value,
                "new_value": value
            })

        # Detect deleted entries
        for name, value in old_entries.items():

            if name not in new_entries:

                changes.append({
                    "timestamp": datetime.now().isoformat(
                        timespec="seconds"
                    ),
                    "registry_path": "HKCU\\" + TEST_PATH,
                    "value_name": name,
                    "change_type": "DELETED",
                    "old_value": value,
                    "new_value": None
                })

        report = {
            "scan_time": datetime.now().isoformat(
                timespec="seconds"
            ),
            "total_changes": len(changes),
            "changes": changes
        }

        with open(
            report_file, "w", encoding="utf-8"
        ) as file:
            json.dump(report, file, indent=4)

        print("=" * 50)
        print("REGISTRY TEST CHANGE DETECTION")
        print("=" * 50)

        print("Total changes detected:", len(changes))

        for change in changes:
            print(
                change["change_type"],
                "-",
                change["value_name"]
            )

        if not changes:
            print("No registry changes detected.")

        print("Report saved:", report_file)
        print("=" * 50)

    except (
        OSError,
        json.JSONDecodeError,
        KeyError,
        TypeError,
        ValueError
    ) as error:

        print("Detection failed:", error)


if __name__ == "__main__":
    detect_changes()
