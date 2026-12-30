
import winreg

key_path = r"Software\RegistryMonitorDemo"

try:
    with winreg.CreateKey(
        winreg.HKEY_CURRENT_USER,
        key_path
    ) as key:

        winreg.SetValueEx(
            key,
            "TestEntry",
            0,
            winreg.REG_SZ,
            "TestValue"
        )

    print("ADD TEST SUCCESSFUL")
    print("TestEntry = TestValue")

except PermissionError:
    print("Permission denied. Run with appropriate permissions.")

except OSError as error:
    print("ERROR:", error)
