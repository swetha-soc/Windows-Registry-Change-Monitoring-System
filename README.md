# Screenshots

Windows Registry Change Monitoring System

The files are unaltered copies of the original screenshots; only the filenames are new.

| File | Area | What it shows | Original filename |
|---|---|---|---|
| 01_Baseline_Creation.png | Baseline | Baseline script reading the keys and saving baseline.json. An earlier run; the demo key did not exist yet. | 22 Final Registry Baseline.png |
| 02_Add_Test_Run.png | ADD test | add_test.py creates TestEntry. | Test 01 Add test.png |
| 03_Add_Detected_Continuous.png | ADD test, continuous monitoring | Continuous monitor detects ADD of TestEntry. | Test 02 Add Detection.png |
| 04_Modify_Test_Run.png | MODIFY test | modify_test.py changes TestEntry. | Test 03 Modify Test.png |
| 05_Modify_Detected_Continuous.png | MODIFY test, continuous monitoring | Continuous monitor detects MODIFY. | Test 04 Modify Detection.png |
| 06_Delete_Test_Run.png | DELETE test | delete_test.py removes TestEntry. | Test 05 Delete test.png |
| 07_Delete_Detected_Continuous.png | DELETE test, continuous monitoring | Continuous monitor detects DELETE. | Test 06 Delete Detection.png |
| 08_Continuous_Monitor_Event_Log.png | Continuous monitoring | The six events saved in continuous_monitor.jsonl. | 07 Continuous Monitor log.png |
| 09_Change_Detector_Added.png | Change detection | Change detector reports ADDED for DemoEntry. | 09 Registry new entry detection.png |
| 10_Change_Detector_Modified.png | Change detection | Change detector reports MODIFIED for DemoEntry. | 11 registry modified entry detection.png |
| 11_Change_Detector_Deleted.png | Change detection | Change detector reports DELETED for DemoEntry. | 12 registry deleted entry detection.png |
| 12_Integrity_Verified.png | SHA-256 integrity | Baseline matches its saved SHA-256 value. | 08 Integrity Verified.png |
| 13_Integrity_Warning.png | SHA-256 integrity | Warning after the baseline file was modified for testing. | 09 Integrity Warning.png |
| 14_Integrity_Restored.png | SHA-256 integrity | Verified again after restoration. | 10 Integrity Restored.png |
| 15_Suspicious_Scan_HKCU.png | Supporting: suspicious registry scan | Selected security-related values under HKCU listed for review. | 11A_Suspicious_Scan_HKCU.png |
| 16_Suspicious_Scan_HKLM.png | Supporting: suspicious registry scan | Part of the values under HKLM listed for review. | 11B_Suspicious_Scan_HKLM.png |
| 17_Risk_Analysis.png | Risk analysis | No configured risk indicator detected. | 51 Risk Analyzer Verified.png |
| 18_Alert_Generation.png | Alert generation | 8 checks performed, 0 alerts. | 53 Alert_Generator_Integration_Test.png |
| 19_Security_Logger.png | Security logging | Security log updated. | 54  Security Logger Integration Test.png |
| 20_Security_Log_Content.png | Security logging | Part of the security log. | 17B_Security_Log_Content part2.png |
| 21_Consolidated_Report_Generation.png | Consolidated report | Report generated: 10 entries, 0 changes, 6 events, 0 alerts, 50 log entries. | 55 Final Security Report Integration Test.png |
| 22_Consolidated_Report_Changes.png | Consolidated report | JSON section for changes and monitoring events. | 56 Consolidated_Security_Report_JSON part2.png |
| 23_Consolidated_Report_Alerts_Log.png | Consolidated report | JSON section for alerts and security log. | 56 Consolidated_Security_Report_JSON part4.png |
| 24_KVMS_Certificate_Warning.png | Supporting: review reason | Certificate validity warning for KVMS Pro Lite. Not proof of malware. | 46 KVMS Digital signature.png |
| 25_Latest_Windows_Run_Part1.png | Registry monitoring, latest run | Run of 22 December 2026, 10:26:52, with entry statuses. | Registry Monitor Windows Verified.png |
| 26_Latest_Windows_Run_Part2.png | Registry monitoring, latest run | 10 entries, 9 approved, 1 review, 0 changes; completed. | Registry Monitor Windows Verified2.png |

## Missing evidence

- A positive risk or alert test with an unsafe security setting was not performed, so both results shown are zero-detection results.
- No screenshot here shows a Windows signature validity result for OneDrive, Microsoft Edge, SecurityHealth, the Realtek service or Avast.
- No newer baseline creation screenshot is included; 01 is from an earlier run.
