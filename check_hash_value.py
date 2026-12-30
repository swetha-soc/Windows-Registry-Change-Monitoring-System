from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
reports_folder = project_folder / "reports"

for filename in ["baseline.json", "baseline.sha256", "baseline_new.sha256"]:
    path = reports_folder / filename
    print("\n", filename)
    if path.exists():
        print("Last modified:", path.stat().st_mtime)
    else:
        print("Not found")
