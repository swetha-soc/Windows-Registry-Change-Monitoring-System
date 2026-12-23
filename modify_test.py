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
            "ModifiedValue"
        )

    print("MODIFY TEST SUCCESSFUL")
    print("TestEntry = ModifiedValue")

except Exception as error:
    print("ERROR:", error)
