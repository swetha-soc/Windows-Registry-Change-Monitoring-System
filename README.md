# Windows Registry Change Monitoring System

**A Python-Based Cybersecurity Project**

## Project Overview

The Windows Registry Change Monitoring System is a Python-based project developed to monitor selected Windows Registry locations and identify changes that may require security review.

The Windows Registry stores important system and application configuration settings. Unauthorized changes to registry entries may affect system behaviour and startup processes.

This project uses registry monitoring, baseline comparison, integrity checking, suspicious indicator analysis, and security logging to help identify and record registry changes.

## Project Objectives

- Monitor selected Windows autorun registry locations.
- Detect registry entries that are added, modified, or deleted.
- Create and compare registry baseline snapshots.
- Verify baseline integrity using SHA-256 hashing.
- Review selected suspicious registry indicators.
- Generate monitoring reports and security logs.

## Technologies Used

- Python
- Windows Registry
- Python `winreg` module
- `hashlib` and SHA-256
- JSON
- Windows Operating System

## Main Features

### 1. Registry Monitoring
Monitors selected Run and RunOnce registry locations under HKCU and HKLM.

### 2. Baseline Creation
Creates registry snapshots that can be used for comparison.

### 3. Change Detection
Identifies ADD, MODIFY, and DELETE changes in monitored registry data.

### 4. Integrity Checking
Uses SHA-256 hashing to verify baseline integrity.

### 5. Suspicious Indicator Analysis
Checks selected registry locations related to security settings and system behaviour.

### 6. Continuous Monitoring
Supports periodic monitoring with a configured interval of 30 seconds.

### 7. Alert Generation and Logging
Records monitoring results and generates alerts when configured conditions are detected.

### 8. Consolidated Security Report
Collects monitoring results into a consolidated JSON report.

## Project Modules

| File Name | Purpose |
|---|---|
| `registry_monitor.py` | Main registry monitoring |
| `registry_baseline.py` | Baseline creation |
| `registry_change_detector.py` | Change detection |
| `registry_integrity_checker.py` | Integrity verification |
| `registry_suspicious_detector.py` | Suspicious indicator checking |
| `registry_risk_analyzer.py` | Risk indicator analysis |
| `registry_alert_generator.py` | Alert generation |
| `registry_security_logger.py` | Security event logging |
| `registry_continuous_monitor.py` | Periodic monitoring |
| `final_security_report.py` | Consolidated report generation |

Additional Python files support testing, cleanup, baseline approval, and hash checking.

## Project Workflow

1. Read selected Windows Registry locations.
2. Create or load a baseline snapshot.
3. Monitor registry data periodically.
4. Compare current data with the baseline.
5. Identify ADD, MODIFY, and DELETE changes.
6. Review selected suspicious indicators.
7. Generate logs and alerts when applicable.
8. Save monitoring results and reports.

## Latest Project Results

The latest recorded consolidated report contains:

- Total autorun entries: 10
- Approved entries: 9
- Review-required entries: 1
- Latest detected changes: 0
- Continuous monitoring events: 6
- Security alerts: 0
- Security log entries: 50
- Monitoring interval: 30 seconds

The review-required entry, KVMS Pro Lite, was flagged because of a certificate validity warning. This does not confirm that the entry is malware.

## Project Limitations

- The project monitors selected registry locations, not the entire Windows Registry.
- Risk analysis is limited to configured indicators.
- Zero alerts do not guarantee that a system is completely malware-free.
- A positive test of an unsafe security-setting modification was not performed.

## Requirements

- Windows operating system
- Python installed
- Access permissions required to read the selected registry locations

## How to Use

1. Download or clone this repository.
2. Open the project folder in Windows.
3. Open the source code folder.
4. Run the required Python monitoring scripts.
5. Review the generated reports and log files.

Use the test scripts only for their intended safe demonstration purposes. Do not modify important Windows Registry settings for testing.

## Project Deliverables

- Python source code
- Registry monitoring toolkit
- Project documentation
- Monitoring screenshots
- Baseline and integrity check evidence
- Architecture and workflow diagrams
- Final project presentation

## Internship Details

**Company:** Unified Mentor Pvt. Ltd.  
**Domain:** Cybersecurity  
**Project:** Windows Registry Change Monitoring System  
**Internship Duration:** 05 December 2026 – 05 March 2027

## Conclusion

This project demonstrates a practical approach to monitoring selected Windows Registry locations, detecting changes, checking baseline integrity, and recording security-related information using Python.

