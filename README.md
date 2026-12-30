# Windows Registry Change Monitoring System

A Python-based Windows Registry Monitoring System developed as part of the Cybersecurity Internship at Unified Mentor Pvt. Ltd.

This project monitors selected Windows Registry locations, detects registry changes, checks baseline integrity, identifies entries that require security review, and generates security reports.

## Project Overview

The Windows Registry stores important Windows and application configuration settings. Unauthorized or unexpected changes to registry entries may create security risks.

This project provides a monitoring toolkit to track selected registry locations and analyse changes using Python.

## Objectives

- Monitor selected Windows Registry locations.
- Detect added, modified, and deleted registry entries.
- Create and verify registry baselines.
- Analyse autorun entries using an allowlist.
- Identify entries that require further security review.
- Generate monitoring logs and consolidated security reports.

## Technologies Used

- Python 3
- Windows Registry (`winreg`)
- JSON
- SHA-256
- Windows OS

## Key Features

1. Registry Baseline Creation
2. Registry Change Detection (ADD, MODIFY, DELETE)
3. Continuous Monitoring (30-second interval)
4. Baseline Integrity Verification
5. Autorun Allowlist Analysis
6. Security Risk Analysis
7. Alert Generation
8. Security Logging
9. Consolidated JSON Report Generation

## Project Results

Latest recorded results (28 December 2026):

| Metric | Result |
|---|---:|
| Autorun entries | 10 |
| Approved entries | 9 |
| Review-required entries | 1 |
| Detected changes | 0 |
| Security alerts | 0 |
| Continuous monitoring events | 6 |
| Security log entries | 60 |
| Monitoring interval | 30 seconds |

**Note:** KVMS Pro Lite was classified as review-required. This classification does not confirm that the entry is malicious. Zero alerts do not guarantee that the system is completely malware-free.

## Project Diagrams

- [System Architecture](01_System_Architecture.png)
- [Project Workflow](02_Project_Workflow.png)
- [Change Detection Flowchart](03_Change_Detection_Flowchart.png)

## Project Documentation

- [Final Project Report](Windows_Registry_Monitoring_Report_Submission.pdf)
- [Research Paper](Windows_Registry_Monitoring_Research_Paper.pdf)
- [Final Project Presentation](Windows_Registry_Monitoring_System_Presentation.pdf)
- [Screenshot Index](Screenshot_Index.csv)

## Source Code

The repository contains Python scripts for baseline creation, monitoring, change detection, integrity checking, risk analysis, alert generation, logging, and report generation.

## Requirements

- Windows operating system
- Python 3
- Appropriate permissions to read the selected registry locations

## How to Run

1. Download or clone this repository.
2. Open the project folder in Windows.
3. Run the required Python scripts using Python 3.
4. Create the registry baseline.
5. Run the monitoring and analysis scripts.
6. Review the generated JSON reports and security logs.

Run scripts in the appropriate workflow order. Some operations may require administrator permissions.

## Limitations

- Only configured registry locations are monitored.
- Monitoring works while the monitoring script is running.
- Short-lived changes may be missed by periodic polling.
- Review-required entries need manual investigation.
- This project is not a complete malware detection solution.
- The monitoring toolkit does not provide automatic protection against all registry threats.

## Internship Details

**Organisation:** Unified Mentor Pvt. Ltd.  
**Internship Domain:** Cybersecurity  
**Duration:** 5 December 2026 – 5 March 2027

## Author

**SWETHA KB**

---

This project is developed for educational and cybersecurity learning purposes.
