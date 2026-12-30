
import winreg
from datetime import datetime

SUSPICIOUS_PATTERNS = [
    {
        "name": "Windows Defender Security Policy",
        "path": r"Software\Policies\Microsoft\Windows Defender"
    },
    {
        "name": "Windows Firewall Security Policy",
        "path": r"Software\Policies\Microsoft\WindowsFirewall"
    },
    {
        "name": "User Account Control (UAC)",
        "path": r"Software\Microsoft\Windows\CurrentVersion\Policies\System"
    },
    {
        "name": "Windows Shell Configuration",
        "path": r"Software\Microsoft\Windows NT\CurrentVersion\Winlogon"
    }
]

REGISTRY_HIVES = [
    ("HKCU", winreg.HKEY_CURRENT_USER),
    ("HKLM", winreg.HKEY_LOCAL_MACHINE)
]


def check_registry(root, path):
    try:
        with winreg.OpenKey(root, path, 0, winreg.KEY_READ) as key:
            values = []
            index = 0

            while True:
                try:
                    name, value, value_type = winreg.EnumValue(
                        key, index
                    )

                    values.append((name, str(value)))
                    index += 1

                except OSError as error:
                    if getattr(error, "winerror", None) == 259:
                        break
                    raise

            return "Available", values

    except FileNotFoundError:
        return "Key not found", []

    except PermissionError:
        return "Permission denied", []

    except OSError as error:
        return "Error: " + str(error), []


def main():
    print("=" * 65)
    print("       SUSPICIOUS REGISTRY PATTERN DETECTOR")
    print("=" * 65)

    print(
        "Scan Time:",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    total_values = 0

    for hive_name, root in REGISTRY_HIVES:
        print("\n\nREGISTRY HIVE:", hive_name)
        print("-" * 65)

        for pattern in SUSPICIOUS_PATTERNS:
            print("\nPattern:", pattern["name"])
            print(
                "Registry Path:",
                hive_name + "\\" + pattern["path"]
            )

            status, values = check_registry(
                root, pattern["path"]
            )

            print("Status:", status)

            if values:
                print("Values found:")

                for name, value in values:
                    print(" ", name, "=", value)
                    total_values += 1

            elif status == "Available":
                print("No values found.")

    print("\n" + "=" * 65)
    print(
        "Total registry values available for review:",
        total_values
    )

    print("Scan completed. Manual security review is recommended.")
    print("=" * 65)


if __name__ == "__main__":
    main()
