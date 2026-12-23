
import winreg
import json
from pathlib import Path
from datetime import datetime

CHECKS = [
    {
        "name": "Windows Defender",
        "path": r"Software\Policies\Microsoft\Windows Defender",
        "value": "DisableAntiSpyware",
        "suspicious_value": 1,
        "reason": "Defender policy may be disabled."
    },
    {
        "name": "Windows Defender Real-Time Protection",
        "path": r"Software\Policies\Microsoft\Windows Defender\Real-Time Protection",
        "value": "DisableRealtimeMonitoring",
        "suspicious_value": 1,
        "reason": "Real-time protection may be disabled."
    },
    {
        "name": "Windows Firewall",
        "path": r"Software\Policies\Microsoft\WindowsFirewall\StandardProfile",
        "value": "EnableFirewall",
        "suspicious_value": 0,
        "reason": "Windows Firewall may be disabled."
    },
    {
        "name": "Windows Firewall",
        "path": r"Software\Policies\Microsoft\WindowsFirewall\DomainProfile",
        "value": "EnableFirewall",
        "suspicious_value": 0,
        "reason": "Domain Firewall may be disabled."
    },
    {
        "name": "Windows Firewall",
        "path": r"Software\Policies\Microsoft\WindowsFirewall\PublicProfile",
        "value": "EnableFirewall",
        "suspicious_value": 0,
        "reason": "Public Firewall may be disabled."
    },
    {
        "name": "User Account Control",
        "path": r"Software\Microsoft\Windows\CurrentVersion\Policies\System",
        "value": "EnableLUA",
        "suspicious_value": 0,
        "reason": "UAC may be disabled."
    },
    {
        "name": "Winlogon Shell",
        "path": r"Software\Microsoft\Windows NT\CurrentVersion\Winlogon",
        "value": "Shell",
        "suspicious_value": "cmd.exe",
        "reason": "Unexpected Shell replacement detected."
    },
    {
        "name": "Winlogon Userinit",
        "path": r"Software\Microsoft\Windows NT\CurrentVersion\Winlogon",
        "value": "Userinit",
        "suspicious_value": "cmd.exe",
        "reason": "Unexpected Userinit modification detected."
    }
]

def check_setting(item):
    try:
        with winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            item["path"],
            0,
            winreg.KEY_READ
        ) as key:

            value, value_type = winreg.QueryValueEx(
                key, item["value"]
            )

            observed = str(value).strip().lower()
            expected = str(item["suspicious_value"]).strip().lower()

            if observed == expected:
                return {
                    "severity": "HIGH",
                    "category": item["name"],
                    "registry_path": item["path"],
                    "value_name": item["value"],
                    "observed_value": value,
                    "reason": item["reason"]
                }

    except FileNotFoundError:
        pass
    except PermissionError:
        print("Permission denied:", item["name"])
    except OSError as error:
        print("Registry read error:", error)

    return None

def main():
    project_folder = Path(__file__).resolve().parent.parent
    reports_folder = project_folder / "reports"
    reports_folder.mkdir(parents=True, exist_ok=True)

    alerts = []

    print("=" * 60)
    print("       AUTOMATIC REGISTRY ALERT GENERATOR")
    print("=" * 60)

    for item in CHECKS:
        alert = check_setting(item)

        if alert:
            alerts.append(alert)
            print("\nALERT:", alert["category"])
            print("Registry path:", alert["registry_path"])
            print("Value name:", alert["value_name"])
            print("Observed value:", alert["observed_value"])
            print("Reason:", alert["reason"])

    report = {
        "scan_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_checks": len(CHECKS),
        "total_alerts": len(alerts),
        "alerts": alerts,
        "note": (
            "Alerts indicate suspicious registry configurations "
            "and require manual investigation. They are not proof of malware."
        )
    }

    report_file = reports_folder / "registry_alerts.json"

    with open(report_file, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\nTotal checks performed:", len(CHECKS))
    print("Total alerts generated:", len(alerts))
    print("Alert report saved:", report_file)

    if not alerts:
        print("No configured alert indicators detected.")

    print("\nScan completed.")
    print("=" * 60)

if __name__ == "__main__":
    main()
