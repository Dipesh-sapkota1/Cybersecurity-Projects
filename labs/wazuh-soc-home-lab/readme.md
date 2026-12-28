# Wazuh SOC Home Lab - SIEM Build, Suricata IDS Integration & Attack Detection

> A self-hosted Wazuh SIEM built across three VMware virtual machines, used to detect a simulated Nmap reconnaissance scan and an SSH brute force attack, with every detection pipeline issue diagnosed and documented along the way.

---

## Summary

This lab stands up Wazuh 5.0.0 as a self-hosted SIEM, enrolls a monitored Ubuntu endpoint, and integrates Suricata as a network IDS on that endpoint. Two attacks were then run against the endpoint from a separate Kali Purple attacker VM: an Nmap stealth scan and an SSH brute force attempt using Hydra. Both were detected, confirmed as true positives against raw log evidence, and mapped to MITRE ATT&CK. Two real pipeline problems surfaced along the way, a disabled Suricata integration and a legacy rule ID scheme that no longer applied to the installed Wazuh version, and both are documented as part of the investigation rather than edited out.

---

## Scenario

A self-directed SOC home lab project: build a working detection pipeline from scratch, then prove it works by generating real attack traffic against it and triaging the results.

- **Environment:** VMware Workstation Pro 17.6.4 on a Windows 11 host, three VMs on an isolated NAT network (VMnet8), plus a Kali Linux shell running under WSL on the host for management access
- **Trigger:** Task 1 of a self-structured 3-week SOC skills plan
- **Scope:** A Wazuh manager/indexer/dashboard VM (`siem`), a monitored Ubuntu endpoint running Suricata and sshd (`ep_prod` / `ubuntu-endpoint`), and a Kali Purple attacker VM

---

## Goals

- [x] Stand up a self-hosted Wazuh SIEM (manager, indexer, dashboard) and enroll an endpoint agent
- [x] Integrate Suricata as a network IDS and surface its alerts in the Wazuh dashboard
- [x] Simulate a network reconnaissance scan (Nmap) from a separate attacker VM and detect it
- [x] Simulate an SSH brute force attack (Hydra) against the endpoint and detect it
- [x] Diagnose and resolve detection pipeline issues encountered along the way
- [x] Map detections to MITRE ATT&CK and produce an IOC list

---

## Skills Demonstrated

- SIEM deployment and agent enrollment (Wazuh manager, indexer, dashboard)
- Network IDS integration (Suricata, custom detection rule authoring)
- Attack simulation (Nmap reconnaissance, Hydra brute force)
- Detection pipeline troubleshooting (integration configuration, log source routing)
- Alert triage and cross-validation against raw logs
- MITRE ATT&CK mapping and IOC documentation
- Adapting to a platform schema change (Wazuh 4.x legacy rule IDs versus the Wazuh 5.0.0 Common Schema)

---

## Tools Used

| Tool | Purpose |
|---|---|
| VMware Workstation Pro 17.6.4 | Hypervisor hosting all three lab VMs |
| Wazuh 5.0.0 | SIEM manager, indexer, and dashboard; central detection and alerting |
| Suricata 8.0.9 | Network IDS on the monitored endpoint, with a custom local detection rule |
| Nmap | Reconnaissance scan simulating an attacker mapping the network |
| Hydra | SSH brute force simulation |
| Kali Purple | Dedicated attacker VM |
| Kali Linux (WSL) | Management shell on the host, used to SSH into the lab VMs |

---

## Technologies & Platforms

- **Operating Systems:** Windows 11 (host), Ubuntu 26.04.1 LTS (siem and endpoint VMs), Kali Linux (attacker VM and WSL shell)
- **Network:** Isolated NAT network (VMnet8), all three VMs on the same subnet
- **Logs/Evidence:** Suricata `eve.json`, `/var/log/auth.log`, Wazuh dashboard findings, exported JSON (`ssh_brute_force.json`, `suricata_alert.json`)
- **Platform:** Home lab (VMware Workstation)

---

## Project Structure

```
wazuh-soc-home-lab/
├── readme.md               ← This file - project overview
├── report.md               ← Full investigation report
├── iocs.csv                ← Indicator of compromise list
├── ssh_brute_force.json    ← Exported SSH brute force finding
├── suricata_alert.json     ← Exported Suricata finding
└── screenshots/
```

---

## Key Outcomes

- Stood up Wazuh 5.0.0 (manager, indexer, dashboard) and enrolled an Ubuntu endpoint agent
- Wrote and deployed a custom Suricata rule to detect a SYN scan pattern, then wired Suricata's `eve.json` into the Wazuh agent
- Detected an Nmap stealth scan (`-sS`) from the attacker VM as a medium severity finding, confirmed against the raw Suricata log
- Detected an SSH brute force attempt run with Hydra as a Wazuh finding mapped to MITRE ATT&CK T1110 (Brute Force), confirmed against the raw `auth.log`
- Diagnosed and fixed a disabled Suricata integration that was silently dropping alerts from the dashboard
- Identified that the lab's task instructions referenced legacy Wazuh 4.x numeric rule IDs, while the installed Wazuh 5.0.0 uses the UUID based Wazuh Common Schema, and adapted the triage workflow accordingly

---

## Screenshots

**Figure 1 - Wazuh dashboard overview**
![Wazuh dashboard overview](./screenshots/01-wazuh-dashboard.png)

**Figure 2 - SSH brute force alert mapped to MITRE ATT&CK**
![SSH alert with MITRE mapping](./screenshots/10-SSH-alert-MITRE.png)

**Figure 3 - Suricata integration disabled, the root cause of missing alerts**
![Suricata integration troubleshooting](./screenshots/12-suricata-integeration-troubleshoot.png)

---

## Diagram

![Lab architecture](./screenshots/lab_architecture.png)

> *Diagram: Three VMware VMs (Kali Purple, siem, and ep_prod) on an isolated NAT network, with a separate Kali Linux WSL shell on the host used for SSH management access.*

---

## Full Report

The complete investigation, including setup steps, attack commands, detection evidence, troubleshooting, triage, MITRE ATT&CK mapping, and recommendations, is documented in [`report.md`](./report.md). The indicator of compromise list is in [`iocs.csv`](./iocs.csv).
