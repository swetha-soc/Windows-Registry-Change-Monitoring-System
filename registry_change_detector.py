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
                    name, value, value_type = winreg.EnumValue(key, index)
                    entries[name] = str(value)
                    index += 1
                except OSError:
                    break
        return entries, "Available"
    except FileNotFoundError:
        return entries, "Key not found"
    except PermissionError:
        return entries, "Permission denied"
    except OSError as error:
        return entries, f"Error: {error}"

def detect_changes():
    project_folder = Path(__file__).resolve().parent.parent
    baseline_file = project_folder / "reports" / "baseline.json"
    reports_folder = project_folder / "reports"

    if not baseline_file.exists():
        print("Error: Baseline file not found.")
        return

    with open(baseline_file, "r", encoding="utf-8") as file:
        baseline = json.load(file)

    changes = []

    print("=" * 55)
    print("       REGISTRY CHANGE DETECTION")
    print("=" * 55)

    for item in baseline["registry_data"]:
        location = item["location"]
        path = item["path"]

        root = next(
            root for name, root, key_path in REGISTRY_KEYS
            if name == location and key_path == path
        )

        old_entries = {
            entry["name"]: entry["value"]
            for entry in item["entries"]
        }

        new_entries, status = read_registry(root, path)

        print(f"\nChecking: {location}\\{path}")
        print("Status:", status)

        if status != "Available":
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
                "timestamp": datetime.now().isoformat(timespec="seconds"),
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
                    "timestamp": datetime.now().isoformat(timespec="seconds"),
                    "location": location,
                    "registry_path": path,
                    "value_name": name,
                    "change_type": "DELETED",
                    "old_value": value,
                    "new_value": None
                })

    report = {
        "scan_time": datetime.now().isoformat(timespec="seconds"),
        "baseline_file": "baseline.json",
        "total_changes": len(changes),
        "changes": changes
    }

    report_file = reports_folder / "change_report.json"

    with open(report_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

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
