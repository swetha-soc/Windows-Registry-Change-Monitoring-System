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
                    name, value, value_type = winreg.EnumValue(key, index)

                    entries.append({
                        "name": name,
                        "value": str(value)
                    })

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


def calculate_hash(file_path):
    return hashlib.sha256(file_path.read_bytes()).hexdigest()


def create_baseline():

    print("=" * 55)
    print("       REGISTRY BASELINE CREATION")
    print("=" * 55)

    project_folder = Path(__file__).resolve().parent.parent
    reports_folder = project_folder / "reports"
    reports_folder.mkdir(exist_ok=True)

    baseline_file = reports_folder / "baseline.json"
    hash_file = reports_folder / "baseline_new.sha256"

    # Preserve an existing baseline instead of silently replacing it.
    if baseline_file.exists():
        print("ERROR: Existing baseline.json found.")
        print("Existing baseline was NOT overwritten.")
        print("Review the baseline before creating a new one.")
        return

    baseline = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "project": "Windows Registry Change Monitoring System",
        "registry_data": []
    }

    for name, root, path in REGISTRY_KEYS:

        entries, status = read_registry(root, path)

        baseline["registry_data"].append({
            "location": name,
            "path": path,
            "status": status,
            "entries": entries
        })

        print(f"\n{name}\\{path}")
        print("Status:", status)
        print("Entries found:", len(entries))

    with open(baseline_file, "w", encoding="utf-8") as file:
        json.dump(baseline, file, indent=4)

    current_hash = calculate_hash(baseline_file)

    with open(hash_file, "w", encoding="utf-8") as file:
        file.write(current_hash)

    print("\nBaseline created successfully!")
    print("SHA-256:", current_hash)
    print("Hash reference saved successfully.")
    print("Saved file:", baseline_file)
    print("=" * 55)


if __name__ == "__main__":
    create_baseline()
