# Windows Event Log Analysis Report

## 1. Project Overview
This project investigates Windows Security Event Logs using Windows Event Viewer to understand authentication activity and identify successful and failed logon events.

## 2. Objective
- Examine Windows EVTX log files.
- Identify successful and failed logon events.
- Understand Event IDs 4624 and 4625.
- Build a basic authentication investigation timeline.

## 3. Tools Used
- Windows Event Viewer
- Kali Linux
- Chainsaw: Not used (optional tool)

## 4. Dataset Details
- Dataset: EVTX-ATTACK-SAMPLES
- File: CA_4624_4625_LogonType2_LogonProc_chrome.evtx
- Format: Windows Event Log (.evtx)
- Events examined: 4

## 5. Event ID Analysis

### Event ID 4625 – Failed Logon
- Account: IEUser
- Logon Type: 2 (Interactive)
- Logon Process: Chrome
- Failure Status: 0xc000006d
- SubStatus: 0xc000006a
- Interpretation: The logon failed because an incorrect password was supplied.

### Event ID 4624 – Successful Logon
- Account: IEUser
- Logon Type: 2 (Interactive)
- Logon Process: Chrome
- Interpretation: Successful interactive logon activity was recorded.

### Event ID 4624 – SYSTEM Service Logon
- Account: SYSTEM
- Logon Type: 5 (Service)
- Process: services.exe
- Interpretation: A service logon occurred under the SYSTEM account. This is generally normal Windows activity.

## 6. Investigation Timeline (UTC)

| Time | Event ID | Account | Result |
|---|---|---|---|
| 13:18:23.627 | 4625 | IEUser | Failed |
| 13:18:25.377 | 4624 | SYSTEM | Successful |
| 13:18:27.714 | 4624 | IEUser | Successful |
| 13:18:27.714 | 4624 | IEUser | Successful |

## 7. Findings and Observations
- One failed logon event was identified.
- Three successful logon events were identified.
- The failed logon was associated with an incorrect password.
- Two successful IEUser events were recorded close together.
- A SYSTEM service logon was also identified.
- No source IP address was recorded in these events.

## 8. Security Assessment
The events demonstrate both failed and successful authentication activity. The close timing and shared identifiers provide useful correlation points for investigation. However, this small sample does not establish brute-force activity or prove malicious access.

## 9. Conclusion
Windows Event Viewer was used to examine four Windows Security events. The investigation identified Event IDs 4624 and 4625 and demonstrated how logon type, account name, process information, timestamps, and status codes help a SOC analyst investigate authentication activity.

## 10. Evidence
Screenshots of the Event Viewer analysis are stored in the project's Screenshots folder.
