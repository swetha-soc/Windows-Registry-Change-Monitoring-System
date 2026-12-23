import winreg

TEST_PATH = r"Software\RegistryMonitorDemo"

try:
    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        TEST_PATH,
        0,
        winreg.KEY_READ
    ) as key:
        subkey_count, value_count, last_modified = winreg.QueryInfoKey(key)

    if subkey_count == 0 and value_count == 0:
        winreg.DeleteKey(
            winreg.HKEY_CURRENT_USER,
            TEST_PATH
        )
        print("Empty demo test key removed successfully.")

    else:
        print("Demo key is not empty.")
        print("No deletion performed.")
        print("Subkeys:", subkey_count)
        print("Values:", value_count)

except FileNotFoundError:
    print("Demo test key is already removed or not found.")

except PermissionError:
    print("Permission denied. Cleanup was not performed.")

except OSError as error:
    print("Cleanup error:", error)
