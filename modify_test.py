import winreg

key_path = r"Software\RegistryMonitorDemo"

try:
    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        key_path,
        0,
        winreg.KEY_SET_VALUE
    ) as key:

        winreg.SetValueEx(
            key,
            "TestEntry",
            0,
            winreg.REG_SZ,
            "SecondModifiedValue"
        )

    print("MODIFY TEST SUCCESSFUL")
    print("TestEntry = SecondModifiedValue")

except OSError as error:
    print("ERROR:", error)
