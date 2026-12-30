
import winreg
import os
from datetime import datetime


def read_value(root, path, value_name):
    try:
        with winreg.OpenKey(
            root, path, 0, winreg.KEY_READ
        ) as key:
            value, value_type = winreg.QueryValueEx(
                key, value_name
            )
            return value, "SUCCESS"

    except FileNotFoundError:
        return None, "NOT_FOUND"

    except PermissionError:
        return None, "ACCESS_DENIED"

    except OSError as error:
        return None, "READ_ERROR: " + str(error)


def analyze_risks():
    findings = []
    scan_errors = []

    print("=" * 60)
    print("       WINDOWS REGISTRY RISK ANALYZER")
    print("=" * 60)

    print(
        "Analysis Time:",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    def check_value(root, path, name):
        value, status = read_value(root, path, name)

        if status not in ("SUCCESS", "NOT_FOUND"):
            scan_errors.append(
                path + "\\" + name + " - " + status
            )

        return value

    # 1. Windows Defender policy
    defender_path = (
        r"Software\Policies\Microsoft\Windows Defender"
    )

    defender_value = check_value(
        winreg.HKEY_LOCAL_MACHINE,
        defender_path,
        "DisableAntiSpyware"
    )

    if defender_value == 1:
        findings.append(
            "WARNING: Defender policy disable setting detected."
        )

    # 2. Windows Defender Real-Time Protection
    realtime_path = (
        defender_path + r"\Real-Time Protection"
    )

    realtime_value = check_value(
        winreg.HKEY_LOCAL_MACHINE,
        realtime_path,
        "DisableRealtimeMonitoring"
    )

    if realtime_value == 1:
        findings.append(
            "WARNING: Defender real-time monitoring "
            "disable setting detected."
        )

    # 3. User Account Control
    uac_path = (
        r"Software\Microsoft\Windows\CurrentVersion"
        r"\Policies\System"
    )

    uac_value = check_value(
        winreg.HKEY_LOCAL_MACHINE,
        uac_path,
        "EnableLUA"
    )

    if uac_value == 0:
        findings.append(
            "WARNING: UAC appears to be disabled."
        )

    # 4. Windows Firewall profiles
    firewall_paths = [
        r"System\CurrentControlSet\Services\SharedAccess"
        r"\Parameters\FirewallPolicy\DomainProfile",

        r"System\CurrentControlSet\Services\SharedAccess"
        r"\Parameters\FirewallPolicy\StandardProfile",

        r"System\CurrentControlSet\Services\SharedAccess"
        r"\Parameters\FirewallPolicy\PublicProfile"
    ]

    for path in firewall_paths:
        firewall_value = check_value(
            winreg.HKEY_LOCAL_MACHINE,
            path,
            "EnableFirewall"
        )

        if firewall_value == 0:
            findings.append(
                "WARNING: Firewall disabled setting found in "
                + path
            )

    # 5. Windows Shell configuration
    shell_path = (
        r"Software\Microsoft\Windows NT"
        r"\CurrentVersion\Winlogon"
    )

    shell_value = check_value(
        winreg.HKEY_LOCAL_MACHINE,
        shell_path,
        "Shell"
    )

    if shell_value is not None:
        if str(shell_value).strip().lower() != "explorer.exe":
            findings.append(
                "WARNING: Unusual Windows Shell "
                "configuration detected."
            )

    # 6. Windows Userinit configuration
    userinit_value = check_value(
        winreg.HKEY_LOCAL_MACHINE,
        shell_path,
        "Userinit"
    )

    windows_folder = os.environ.get("SystemRoot", r"C:\Windows")

    expected_userinit = os.path.join(
        windows_folder, "system32", "userinit.exe,"
    )

    if userinit_value is not None:
        actual_userinit = str(userinit_value).strip().lower()

        if actual_userinit != expected_userinit.lower():
            findings.append(
                "WARNING: Unusual Userinit "
                "configuration detected."
            )

    # Display analysis results
    print("\nRISK ANALYSIS RESULTS")
    print("-" * 60)

    if findings:
        for finding in findings:
            print(finding)

        print("\nTotal warnings:", len(findings))
        print("Manual security review is recommended.")

    else:
        print("No configured risk indicators were detected.")

    # Display scan errors separately
    print("\nREGISTRY SCAN STATUS")
    print("-" * 60)

    if scan_errors:
        print("Scan completed with errors.")

        for error in scan_errors:
            print("READ ISSUE:", error)

        print("Some registry settings could not be checked.")

    else:
        print("No registry read errors detected.")

    print("\nAnalysis completed.")
    print("=" * 60)


if __name__ == "__main__":
    analyze_risks()
