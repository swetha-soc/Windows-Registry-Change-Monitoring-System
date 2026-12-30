
import winreg
import json
from pathlib import Path
from datetime import datetime

TEST_PATH = r"Software\RegistryMonitorDemo"


def create_test_baseline():

    project_folder = Path(__file__).resolve().parent.parent
    reports_folder = project_folder / "reports"

    reports_folder.mkdir(parents=True, exist_ok=True)

    baseline_file = reports_folder / "test_baseline.json"

    # Protect existing test baseline
    if baseline_file.exists():
        print("ERROR: Existing test_baseline.json found.")
        print("Existing test baseline was NOT overwritten.")
        print("Delete it manually only when a new test baseline is required.")
        return

    try:

        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            TEST_PATH,
            0,
            winreg.KEY_READ
        ) as key:

            entries = []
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

        baseline = {
            "created_at": datetime.now().isoformat(
                timespec="seconds"
            ),
            "project": "Registry Test Baseline",
            "registry_data": [
                {
                    "location": "HKCU",
                    "path": TEST_PATH,
                    "status": "Available",
                    "entries": entries
                }
            ]
        }

        with open(
            baseline_file, "w", encoding="utf-8"
        ) as file:
            json.dump(baseline, file, indent=4)

        print("Test baseline created successfully!")
        print("Registry entries:", len(entries))
        print("Saved file:", baseline_file)

    except OSError as error:
        print("Test baseline creation failed:", error)


if __name__ == "__main__":
    create_test_baseline()
