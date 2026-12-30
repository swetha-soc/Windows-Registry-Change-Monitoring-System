
import winreg
import json
import hashlib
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
    entries = []

    try:
        with winreg.OpenKey(root, path, 0, winreg.KEY_READ) as key:
            index = 0

            while True:
                try:
                    name, value, value_type = winreg.EnumValue(
                        key, index
                    )

                    entries.append({
                        "name": name,
                        "value": str(value),
                        "type": value_type
                    })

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


def calculate_hash(file_path):
    return hashlib.sha256(
        file_path.read_bytes()
    ).hexdigest()


def create_baseline():
    print("=" * 55)
    print("REGISTRY BASELINE CREATION")
    print("=" * 55)

    project_folder = Path(__file__).resolve().parent.parent
    reports_folder = project_folder / "reports"

    reports_folder.mkdir(parents=True, exist_ok=True)

    baseline_file = reports_folder / "baseline.json"
    hash_file = reports_folder / "baseline_new.sha256"

    # Protect existing baseline
    if baseline_file.exists():
        print("\nERROR: Existing baseline.json found.")
        print("Existing baseline was NOT overwritten.")
        print("Review the baseline before creating a new one.")
        print("=" * 55)
        return

    baseline = {
        "created_at": datetime.now().isoformat(
            timespec="seconds"
        ),
        "project": "Windows Registry Change Monitoring System",
        "registry_data": []
    }

    scan_failed = False

    # Read all registry paths
    for name, root, path in REGISTRY_KEYS:

        entries, status = read_registry(root, path)

        print(f"\n{name}\\{path}")
        print("Status:", status)
        print("Entries found:", len(entries))

        if status not in ("Available", "Key not found"):
            scan_failed = True

        baseline["registry_data"].append({
            "location": name,
            "path": path,
            "status": status,
            "entries": entries
        })

    # Stop if registry read errors occur
    if scan_failed:
        print("\nBASELINE CREATION STOPPED.")
        print("Registry read errors were detected.")
        print("Incomplete baseline was NOT saved.")
        print("=" * 55)
        return

    # Save baseline only after successful scan
    try:
        with open(
            baseline_file, "w", encoding="utf-8"
        ) as file:
            json.dump(baseline, file, indent=4)

        current_hash = calculate_hash(baseline_file)

        with open(
            hash_file, "w", encoding="utf-8"
        ) as file:
            file.write(current_hash)

    except OSError as error:
        print("\nERROR: Baseline could not be saved.")
        print("Reason:", error)
        print("=" * 55)
        return

    print("\nBaseline created successfully!")
    print("SHA-256:", current_hash)
    print("Hash reference saved successfully.")
    print("Saved file:", baseline_file)
    print("=" * 55)


if __name__ == "__main__":
    create_baseline()
