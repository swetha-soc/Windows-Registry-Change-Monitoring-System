
import winreg
import json
from pathlib import Path
from datetime import datetime

REGISTRY_KEYS = [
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


def read_registry(root, path):
    entries = {}

    try:
        with winreg.OpenKey(root, path, 0, winreg.KEY_READ) as key:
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

        return entries, "Available"

    except FileNotFoundError:
        return entries, "Key not found"

    except PermissionError:
        return entries, "Permission denied"

    except OSError as error:
        return entries, "Error: " + str(error)


def detect_changes():
    project_folder = Path(__file__).resolve().parent.parent
    reports_folder = project_folder / "reports"
    baseline_file = reports_folder / "baseline.json"

    if not baseline_file.exists():
        print("ERROR: Baseline file not found.")
        return

    try:
        with open(
            baseline_file, "r", encoding="utf-8"
        ) as file:
            baseline = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("ERROR: Baseline file could not be read.")
        print("Reason:", error)
        return

    if (
        not isinstance(baseline, dict)
        or not isinstance(baseline.get("registry_data"), list)
    ):
        print("ERROR: Invalid baseline structure.")
        return

    changes = []

    print("=" * 55)
    print("REGISTRY CHANGE DETECTION")
    print("=" * 55)

    for item in baseline["registry_data"]:

        if not isinstance(item, dict):
            print("Invalid baseline entry. Comparison stopped.")
            return

        location = item.get("location")
        path = item.get("path")
        old_data = item.get("entries")

        if not isinstance(location, str):
            print("Invalid registry location in baseline.")
            return

        if not isinstance(path, str):
            print("Invalid registry path in baseline.")
            return

        if not isinstance(old_data, list):
            print("Invalid registry entries in baseline.")
            return

        root = next(
            (root for name, root, key_path in REGISTRY_KEYS
             if name == location and key_path == path),
            None
        )

        if root is None:
            print("Unknown registry location:", location, path)
            continue

        old_entries = {}

        try:
            for entry in old_data:
                if not isinstance(entry, dict):
                    raise ValueError("Invalid entry format")

                entry_name = entry.get("name")
                entry_value = entry.get("value")

                if not isinstance(entry_name, str):
                    raise ValueError("Invalid entry name")

                if not isinstance(entry_value, str):
                    raise ValueError("Invalid entry value")

                old_entries[entry_name] = entry_value

        except ValueError as error:
            print("Invalid baseline entries:", error)
            return

        new_entries, status = read_registry(root, path)

        print(f"\nChecking: {location}\\{path}")
        print("Status:", status)

        if status == "Key not found":
            if item.get("status") == "Key not found":
                new_entries = {}
            else:
                print("Key missing since baseline creation.")
                print("Comparison skipped for this location.")
                continue

        elif status != "Available":
            print("Comparison skipped for this location.")
            continue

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
                "location": location,
                "registry_path": path,
                "value_name": name,
                "change_type": change_type,
                "old_value": old_value,
                "new_value": value
            })

        for name, value in old_entries.items():

            if name not in new_entries:
                changes.append({
                    "timestamp": datetime.now().isoformat(
                        timespec="seconds"
                    ),
                    "location": location,
                    "registry_path": path,
                    "value_name": name,
                    "change_type": "DELETED",
                    "old_value": value,
                    "new_value": None
                })

    report = {
        "scan_time": datetime.now().isoformat(
            timespec="seconds"
        ),
        "baseline_file": "baseline.json",
        "total_changes": len(changes),
        "changes": changes
    }

    try:
        reports_folder.mkdir(parents=True, exist_ok=True)

        report_file = reports_folder / "change_report.json"

        with open(
            report_file, "w", encoding="utf-8"
        ) as file:
            json.dump(report, file, indent=4)

    except OSError as error:
        print("\nERROR: Change report could not be saved.")
        print("Reason:", error)
        return

    print("\nTotal changes detected:", len(changes))

    for change in changes:
        print(
            change["change_type"],
            "-",
            change["value_name"]
        )

    if not changes:
        print("No registry changes detected.")

    print("\nChange report saved:", report_file)
    print("=" * 55)


if __name__ == "__main__":
    detect_changes()
