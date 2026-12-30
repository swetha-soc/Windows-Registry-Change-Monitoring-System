import winreg

TEST_PATH = r"Software\RegistryMonitorDemo"

try:
    with winreg.CreateKeyEx(
        winreg.HKEY_CURRENT_USER,
        TEST_PATH,
        0,
        winreg.KEY_SET_VALUE
    ) as key:

        winreg.SetValueEx(
            key,
            "ContinuousTest",
            0,
            winreg.REG_SZ,
            "Continuous Monitoring Test"
        )

    print("Safe test entry modified successfully!")
    print("Registry: HKCU\\" + TEST_PATH)
    print("Entry: ContinuousTest")
    print("New Value: Continuous Monitoring Test")

except OSError as error:
    print("Test entry modification failed:", error)
