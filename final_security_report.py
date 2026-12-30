
import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_DIR = os.path.join(BASE_DIR, "reports")

baseline_file = os.path.join(REPORT_DIR, "baseline.json")
change_file = os.path.join(REPORT_DIR, "change_report.json")
alert_file = os.path.join(REPORT_DIR, "registry_alerts.json")
continuous_file = os.path.join(REPORT_DIR, "continuous_monitor.jsonl")
security_log_file = os.path.join(REPORT_DIR, "registry_security.log")
hash_file = os.path.join(REPORT_DIR, "baseline_new.sha256")

output_file = os.path.join(
    REPORT_DIR, "consolidated_security_report.json"
)


def load_json(file_path):
    if not os.path.exists(file_path):
        print("Warning: File not found:", file_path)
        return {}

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, dict):
            return data

        print("Warning: Invalid report format:", file_path)
        return {}

    except (json.JSONDecodeError, OSError) as error:
        print("Warning: Could not read", file_path)
        print("Reason:", error)
        return {}


def read_continuous_logs():
    events = []

    if not os.path.exists(continuous_file):
        return events

    try:
        with open(continuous_file, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    try:
                        event = json.loads(line)

                        if isinstance(event, dict):
                            events.append(event)

                    except json.JSONDecodeError:
                        print("Warning: Invalid continuous log line skipped.")

    except OSError as error:
        print("Warning: Could not read continuous logs:", error)

    return events


def read_security_logs():
    if not os.path.exists(security_log_file):
        return []

    try:
        with open(
            security_log_file, "r", encoding="utf-8"
        ) as file:
            return [
                line.strip()
                for line in file
                if line.strip()
            ]

    except OSError as error:
        print("Warning: Could not read security log:", error)
        return []


def read_hash():
    if not os.path.exists(hash_file):
        return None

    try:
        with open(hash_file, "r", encoding="utf-8") as file:
            return file.read().strip()

    except OSError as error:
        print("Warning: Could not read hash file:", error)
        return None


def main():
    os.makedirs(REPORT_DIR, exist_ok=True)

    print("=" * 55)
    print("       CONSOLIDATED SECURITY REPORT")
    print("=" * 55)

    # Load report data
    baseline = load_json(baseline_file)
    change_report = load_json(change_file)
    alert_report = load_json(alert_file)

    # Count baseline entries
    registry_summary = []
    baseline_data = baseline.get("registry_data", [])

    if isinstance(baseline_data, list):
        for item in baseline_data:
            if not isinstance(item, dict):
                continue

            entries = item.get("entries", [])

            if not isinstance(entries, list):
                entries = []

            registry_summary.append({
                "location": item.get("location"),
                "registry_path": item.get("path"),
                "status": item.get("status"),
                "entry_count": len(entries)
            })

    total_autorun_entries = 0

    for item in registry_summary:
        path = item.get("registry_path", "")

        if isinstance(path, str):
            if path.endswith("\\Run") or path.endswith("\\RunOnce"):
                if item.get("status") == "Available":
                    total_autorun_entries += item["entry_count"]

    # Read monitoring events and security logs
    continuous_events = read_continuous_logs()
    security_log = read_security_logs()

    # Read SHA-256 reference
    sha256_reference = read_hash()

    # Validate change and alert data
    changes = change_report.get("changes", [])
    alerts = alert_report.get("alerts", [])

    if not isinstance(changes, list):
        changes = []

    if not isinstance(alerts, list):
        alerts = []

    # Build consolidated report
    report = {
        "report_generated_at": datetime.now().isoformat(
            timespec="seconds"
        ),

        "project": "Windows Registry Change Monitoring System",

        "baseline": {
            "created_at": baseline.get("created_at"),
            "registry_summary": registry_summary,
            "total_autorun_entries": total_autorun_entries
        },

        "change_detection": {
            "scan_time": change_report.get("scan_time"),
            "status": change_report.get("status"),
            "total_changes": len(changes),
            "changes": changes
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
            "total_alerts": len(alerts),
            "alerts": alerts,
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

    # Save consolidated report
    try:
        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

    except OSError as error:
        print("ERROR: Could not save consolidated report.")
        print("Reason:", error)
        return

    # Display report summary
    print("\nReport generated successfully!")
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
    main()
