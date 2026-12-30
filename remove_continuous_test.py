import winreg

try:
    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        r"Software\RegistryMonitorDemo",
        0,
        winreg.KEY_SET_VALUE
    ) as key:
        winreg.DeleteValue(key, "ContinuousTest")

    print("Safe test entry removed successfully!")

except FileNotFoundError:
    print("Test entry was not found.")

except PermissionError:
    print("Permission denied. Test entry was not removed.")

except OSError as error:
    print("Error:", error)
