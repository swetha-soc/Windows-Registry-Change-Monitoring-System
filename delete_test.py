import winreg

key_path = r"Software\RegistryMonitorDemo"

try:
    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        key_path,
        0,
        winreg.KEY_SET_VALUE
    ) as key:

        winreg.DeleteValue(key, "TestEntry")

    print("DELETE TEST SUCCESSFUL")
    print("TestEntry deleted")

except Exception as error:
    print("ERROR:", error)
