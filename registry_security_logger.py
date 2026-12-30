
import logging
import json
from pathlib import Path


def setup_logger(reports_folder):
    log_file = reports_folder / "registry_security.log"

    logging.basicConfig(
        filename=str(log_file),
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        encoding="utf-8",
        force=True
    )

    return log_file


def main():
    project_folder = Path(__file__).resolve().parent.parent
    reports_folder = project_folder / "reports"
    reports_folder.mkdir(parents=True, exist_ok=True)

    alert_file = reports_folder / "registry_alerts.json"

    print("=" * 55)
    print("       REGISTRY SECURITY LOGGER")
    print("=" * 55)

    if not alert_file.exists():
        print("Alert report not found. Run alert generator first.")
        return

    try:
        with open(alert_file, "r", encoding="utf-8") as file:
            report = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read alert report:", error)
        return

    if not isinstance(report, dict):
        print("Invalid alert report format.")
        return

    alerts = report.get("alerts", [])

    if not isinstance(alerts, list):
        print("Invalid alerts data in report.")
        return

    log_file = setup_logger(reports_folder)

    logging.info("Registry monitoring session started.")
    logging.info("Scan time: %s", report.get("scan_time"))
    logging.info("Total alerts: %s", report.get("total_alerts", 0))

    for alert in alerts:
        if not isinstance(alert, dict):
            continue

        logging.warning(
            "ALERT | Category: %s | Path: %s | Value: %s | Observed: %s | Reason: %s",
            alert.get("category"),
            alert.get("registry_path"),
            alert.get("value_name"),
            alert.get("observed_value"),
            alert.get("reason")
        )

    if len(alerts) == 0:
        logging.info("No configured alert indicators detected.")

    logging.info("Registry monitoring session completed.")

    print("Security log updated successfully!")
    print("Total alerts recorded:", len(alerts))
    print("Log file:", log_file)
    print("=" * 55)


if __name__ == "__main__":
    main()
