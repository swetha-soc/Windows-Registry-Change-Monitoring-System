import hashlib
from pathlib import Path
from datetime import datetime

def calculate_hash(file_path):
    return hashlib.sha256(file_path.read_bytes()).hexdigest()

def main():
    project_folder = Path(__file__).resolve().parent.parent
    reports_folder = project_folder / "reports"

    baseline_file = reports_folder / "baseline.json"
    hash_file = reports_folder / "baseline_new.sha256"

    print("=" * 55)
    print("REGISTRY BASELINE INTEGRITY CHECKER")
    print("=" * 55)

    if not baseline_file.exists() or not hash_file.exists():
        print("ERROR: Required baseline files are missing.")
        return

    current_hash = calculate_hash(baseline_file)
    saved_hash = hash_file.read_text(encoding="utf-8").strip()

    print("Saved SHA-256:", saved_hash)
    print("Current SHA-256:", current_hash)

    if current_hash == saved_hash:
        print("\nINTEGRITY STATUS: VERIFIED")
        print("No changes detected in baseline file.")
    else:
        print("\nINTEGRITY STATUS: WARNING")
        print("Baseline reference mismatch detected.")
        print("Review required. Reference was NOT changed.")

    print("\nCheck Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("=" * 55)

if __name__ == "__main__":
    main()
