import json
import os
from datetime import datetime

# Project folders
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_DIR = os.path.join(BASE_DIR, "reports")

# Input files
baseline_file = os.path.join(REPORT_DIR, "baseline.json")
change_file = os.path.join(REPORT_DIR, "change_report.json")
alert_file = os.path.join(REPORT_DIR, "registry_alerts.json")
continuous_file = os.path.join(REPORT_DIR, "continuous_monitor.jsonl")
security_log_file = os.path.join(REPORT_DIR, "registry_security.log")
hash_file = os.path.join(REPORT_DIR, "baseline_new.sha256")

# Output file
output_file = os.path.join(
    REPORT_DIR, "consolidated_security_report.json"
)


def load_json(file_path):
    if not os.path.exists(file_path):
        return None

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print("Warning: Could not read", file_path)
        print("Reason:", error)
        return None


# Load report data
baseline = load_json(baseline_file) or {}
change_report = load_json(change_file) or {}
alert_report = load_json(alert_file) or {}

# Count baseline entries
registry_summary = []

for item in baseline.get("registry_data", []):
    registry_summary.append({
        "location": item.get("location"),
        "registry_path": item.get("path"),
        "status": item.get("status"),
        "entry_count": len(item.get("entries", []))
    })

# Read continuous monitoring events
continuous_events = []

if os.path.exists(continuous_file):
    with open(continuous_file, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                try:
                    continuous_events.append(json.loads(line))
                except json.JSONDecodeError:
                    print(
                        "Warning: An invalid continuous log line was skipped."
                    )

# Read security log
security_log = []

if os.path.exists(security_log_file):
    with open(security_log_file, "r", encoding="utf-8") as file:
        security_log = [
            line.strip()
            for line in file
            if line.strip()
        ]

# Read SHA-256 reference
sha256_reference = None

if os.path.exists(hash_file):
    with open(hash_file, "r", encoding="utf-8") as file:
        sha256_reference = file.read().strip()

# Build consolidated report
report = {
    "report_generated_at": datetime.now().isoformat(
        timespec="seconds"
    ),

    "project": "Windows Registry Change Monitoring System",

    "baseline": {
        "created_at": baseline.get("created_at"),
        "registry_summary": registry_summary,
        "total_autorun_entries": sum(
            item["entry_count"]
            for item in registry_summary
            if item.get("status") == "Available"
        )
    },

    "change_detection": {
        "scan_time": change_report.get("scan_time"),
        "status": change_report.get("status"),
        "total_changes": change_report.get("total_changes", 0),
        "changes": change_report.get("changes", [])
    },

    "continuous_monitoring": {
        "total_events": len(continuous_events),
        "events": continuous_events,
        "monitoring_interval_seconds": 30,
        "note": (
            "Monitoring runs only while the monitoring script is active."
        )
    },

    "security_alerts": {
        "scan_time": alert_report.get("scan_time"),
        "total_alerts": alert_report.get("total_alerts", 0),
        "alerts": alert_report.get("alerts", []),
        "note": alert_report.get("note")
    },

    "security_log": {
        "total_log_entries": len(security_log),
        "entries": security_log
    },

    "baseline_integrity": {
        "sha256_reference": sha256_reference,
        "note": (
            "This is the stored reference hash. "
            "Run the integrity checker separately to verify "
            "the current baseline."
        )
    },

    "project_scope_and_limitations": [
        "Monitoring covers only the configured registry paths.",
        "Risk checks use selected indicators and are not comprehensive malware detection.",
        "No configured alerts does not prove that the system is malware-free.",
        "Continuous monitoring operates only while the script is running."
    ]
}

# Save report
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("=" * 55)
print("       CONSOLIDATED SECURITY REPORT")
print("=" * 55)

print("Report generated successfully!")
print("Project:", report["project"])

print(
    "Total autorun entries:",
    report["baseline"]["total_autorun_entries"]
)

print(
    "Detected changes:",
    report["change_detection"]["total_changes"]
)

print(
    "Continuous monitoring events:",
    report["continuous_monitoring"]["total_events"]
)

print(
    "Security alerts:",
    report["security_alerts"]["total_alerts"]
)

print(
    "Security log entries:",
    report["security_log"]["total_log_entries"]
)

print("\nReport saved to:")
print(output_file)

print("=" * 55)


if __name__ == "__main__":
    pass
