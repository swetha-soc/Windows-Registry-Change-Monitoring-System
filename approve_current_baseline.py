import hashlib
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
reports_folder = project_folder / "reports"

baseline_file = reports_folder / "baseline.json"

if not baseline_file.exists():
    print("ERROR: baseline.json not found")
else:
    current_hash = hashlib.sha256(
        baseline_file.read_bytes()
    ).hexdigest()

    for filename in ["baseline.sha256", "baseline_new.sha256"]:
        hash_file = reports_folder / filename

        with open(hash_file, "w", encoding="utf-8") as file:
            file.write(current_hash)

    print("=" * 50)
    print("BASELINE REFERENCE UPDATED")
    print("SHA-256:", current_hash)
    print("Both hash files updated successfully.")
    print("=" * 50)
