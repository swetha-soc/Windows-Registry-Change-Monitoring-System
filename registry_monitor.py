
import winreg
import json
from datetime import datetime
from pathlib import Path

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

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
REPORTS_FOLDER = PROJECT_FOLDER / "reports"

SNAPSHOT_FILE = REPORTS_FOLDER / "registry_snapshot.json"
CHANGE_REPORT_FILE = REPORTS_FOLDER / "change_report.json"
LOG_FILE = REPORTS_FOLDER / "registry_security.log"

ALLOWLIST_FILE = Path(__file__).resolve().parent / "autorun_allowlist.json"

AUTORUN_PREFIXES = (
    "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run",
    "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\RunOnce",
    "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\Run",
    "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\RunOnce"
)

OPTIONAL_PATHS = [
    r"Software\RegistryMonitorDemo"
]


def read_registry():
    current_data = {}

    for name, root, path in REGISTRY_KEYS:

        location = name + "\\" + path
        entries = {}

        try:
            with winreg.OpenKey(
                root, path, 0, winreg.KEY_READ
            ) as key:

                index = 0

                while True:
                    try:
                        entry_name, value, value_type = winreg.EnumValue(
                            key, index
                        )

                        entries[entry_name] = {
                            "value": str(value),
                            "type": value_type
                        }

                        index += 1

                    except OSError as error:

                        if getattr(error, "winerror", None) == 259:
                            break

                        raise

            current_data[location] = entries

        except FileNotFoundError:

            if path in OPTIONAL_PATHS:
                current_data[location] = {}
            else:
                print("\nREGISTRY KEY NOT FOUND")
                print("Location:", location)
                print("Monitoring stopped to protect the previous snapshot.")
                return None

        except (PermissionError, OSError) as error:

            print("\nREGISTRY SCAN ERROR")
            print("Location:", location)
            print("Reason:", error)
            print("Monitoring stopped to protect the previous snapshot.")

            return None

    return current_data


def load_snapshot():

    if not SNAPSHOT_FILE.exists():
        return None

    try:
        with open(
            SNAPSHOT_FILE, "r", encoding="utf-8"
        ) as file:
            data = json.load(file)

        if not isinstance(data, dict):
            print("ERROR: Snapshot format is invalid.")
            return None

        return data

    except (json.JSONDecodeError, OSError):
        print("ERROR: Previous snapshot could not be read.")
        return None


def load_allowlist():

    try:
        with open(
            ALLOWLIST_FILE, "r", encoding="utf-8"
        ) as file:
            data = json.load(file)

        entries = data.get("approved_entries", [])

        if not isinstance(entries, list):
            raise ValueError("approved_entries must be a list")

        return entries

    except (
        OSError,
        json.JSONDecodeError,
        ValueError,
        AttributeError
    ) as error:

        print("Allowlist error:", error)
        return []


def is_approved(location, entry_name, value, approved_entries):

    for item in approved_entries:

        if not isinstance(item, dict):
            continue

        if not isinstance(item.get("location"), str):
            continue

        if not isinstance(item.get("entry"), str):
            continue

        if not isinstance(item.get("value"), str):
            continue

        if (
            item["location"].casefold() == location.casefold()
            and item["entry"].casefold() == entry_name.casefold()
            and item["value"] == value
        ):
            return True

    return False


def extract_executable(command):

    command = command.strip()

    if not command:
        return "Not identified"

    if command.startswith('"'):

        end = command.find('"', 1)

        if end != -1:
            return command[1:end]

    lower_command = command.lower()
    exe_position = lower_command.find(".exe")

    if exe_position != -1:
        return command[:exe_position + 4].strip()

    return command.split()[0]


def analyze_autorun(current_data, approved_entries):

    results = []

    for location, entries in current_data.items():

        if not location.startswith(AUTORUN_PREFIXES):
            continue

        for entry_name, entry_data in entries.items():

            command = entry_data["value"]

            approved = is_approved(
                location,
                entry_name,
                command,
                approved_entries
            )

            results.append({
                "location": location,
                "entry": entry_name,
                "command": command,
                "executable_path": extract_executable(command),
                "status": "APPROVED" if approved else "REVIEW REQUIRED"
            })

    return results


def save_json(file_path, data):

    with open(
        file_path, "w", encoding="utf-8"
    ) as file:
        json.dump(data, file, indent=4)


def detect_changes(old_data, new_data):

    changes = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for location in new_data:

        old_entries = old_data.get(location, {})
        new_entries = new_data[location]

        for entry_name, entry_data in new_entries.items():

            if entry_name not in old_entries:

                changes.append({
                    "time": timestamp,
                    "action": "ADD",
                    "location": location,
                    "entry": entry_name,
                    "new_value": entry_data["value"]
                })

            elif old_entries[entry_name] != entry_data:

                changes.append({
                    "time": timestamp,
                    "action": "MODIFY",
                    "location": location,
                    "entry": entry_name,
                    "old_value": old_entries[entry_name]["value"],
                    "new_value": entry_data["value"]
                })

        for entry_name, entry_data in old_entries.items():

            if entry_name not in new_entries:

                changes.append({
                    "time": timestamp,
                    "action": "DELETE",
                    "location": location,
                    "entry": entry_name,
                    "old_value": entry_data["value"]
                })

    return changes


def main():

    REPORTS_FOLDER.mkdir(parents=True, exist_ok=True)

    print("=" * 55)
    print("WINDOWS REGISTRY CHANGE MONITOR")
    print("=" * 55)

    scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("Scan Time:", scan_time)

    current_data = read_registry()

    if current_data is None:
        print("\nRegistry monitoring could not be completed.")
        print("Previous snapshot has been preserved.")
        return

    previous_data = load_snapshot()

    if SNAPSHOT_FILE.exists() and previous_data is None:
        print("\nMonitoring stopped because the snapshot is invalid.")
        print("Previous snapshot has been preserved.")
        return

    approved_entries = load_allowlist()

    autorun_results = analyze_autorun(
        current_data, approved_entries
    )

    print("\nAUTORUN ALLOWLIST ANALYSIS")
    print("-" * 55)

    for item in autorun_results:

        print("\nEntry:", item["entry"])
        print("Location:", item["location"])
        print("Executable:", item["executable_path"])
        print("Status:", item["status"])

    print("\nTotal autorun entries:", len(autorun_results))

    approved_count = sum(
        item["status"] == "APPROVED"
        for item in autorun_results
    )

    review_count = sum(
        item["status"] == "REVIEW REQUIRED"
        for item in autorun_results
    )

    print("Approved entries:", approved_count)
    print("Entries requiring review:", review_count)

    if previous_data is None:

        save_json(SNAPSHOT_FILE, current_data)

        save_json(CHANGE_REPORT_FILE, {
            "scan_time": scan_time,
            "status": "Initial snapshot created",
            "changes": [],
            "autorun_analysis": autorun_results
        })

        print("\nFIRST SCAN COMPLETED")
        print("Initial registry snapshot saved.")
        print("Run again to check for registry changes.")
        return

    changes = detect_changes(previous_data, current_data)

    if changes:

        print("\nREGISTRY CHANGES DETECTED")

        for change in changes:

            print("\nAction:", change["action"])
            print("Location:", change["location"])
            print("Entry:", change["entry"])

            if "old_value" in change:
                print("Old Value:", change["old_value"])

            if "new_value" in change:
                print("New Value:", change["new_value"])

    else:
        print("\nNo registry changes detected.")

    status = "Changes detected" if changes else "No changes"

    report = {
        "scan_time": scan_time,
        "status": status,
        "total_changes": len(changes),
        "changes": changes,
        "autorun_analysis": autorun_results
    }

    save_json(CHANGE_REPORT_FILE, report)

    if changes:

        with open(
            LOG_FILE, "a", encoding="utf-8"
        ) as file:

            for change in changes:
                file.write(json.dumps(change) + "\n")

    save_json(SNAPSHOT_FILE, current_data)

    print("\nTotal Changes:", len(changes))
    print("Change Report:", CHANGE_REPORT_FILE)
    print("Snapshot Updated:", SNAPSHOT_FILE)
    print("\nRegistry monitoring completed.")
    print("=" * 55)


if __name__ == "__main__":
    main()
