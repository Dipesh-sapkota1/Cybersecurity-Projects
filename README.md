<div align="center">

# Dipesh Sapkota - Cybersecurity Portfolio

**Junior security analyst focused on blue team operations, threat detection, and incident response.**

[![Projects](https://img.shields.io/badge/Projects-5-0d1117?style=for-the-badge&labelColor=238636&color=0d1117)](.)
<<<<<<< HEAD
[![Labs](https://img.shields.io/badge/Labs-2-0d1117?style=for-the-badge&labelColor=f0883e&color=0d1117)](.)
=======
[![Labs](https://img.shields.io/badge/Labs-1-0d1117?style=for-the-badge&labelColor=f0883e&color=0d1117)](.)
>>>>>>> e21b33947f910d94d1f3bd5d281d7942720bc67e
[![Domains](https://img.shields.io/badge/Domains-6-0d1117?style=for-the-badge&labelColor=1f6feb&color=0d1117)](.)
[![MITRE ATT&CK](https://img.shields.io/badge/MITRE%20ATT%26CK-Referenced-0d1117?style=for-the-badge&labelColor=da3633&color=0d1117)](https://attack.mitre.org/)
[![NIST](https://img.shields.io/badge/NIST%20Frameworks-Referenced-0d1117?style=for-the-badge&labelColor=8957e5&color=0d1117)](https://www.nist.gov/cyberframework)

</div>

---

## About Me

I am a cybersecurity student building hands-on skills through home lab investigations, CTF challenges, and structured projects. My work emphasizes detection engineering, log analysis, and understanding attacker behavior at a technical level.

I document everything as if it were a real investigation - because the habit matters as much as the skill.

**Current Certification:** CC ISC2
**Background:** Hospitality to Cybersecurity
**Location:** Kathmandu, Nepal

---

## Career Interests

- Security Operations Center (SOC) - Tier 1 / Tier 2 Analysis
- Incident Response
- Threat Hunting
- Detection Engineering
- Digital Forensics

---

## Skills Demonstrated

| Domain | Skills |
|---|---|
| **Network Analysis** | Packet capture, traffic analysis, protocol inspection |
| **Log Analysis** | Windows Event Logs, Syslog, firewall logs, IDS alerts |
| **Threat Detection** | Signature-based and behavioral detection, alert triage |
| **Detection Engineering** | Custom KQL detection rules, log correlation, SIEM dashboarding |
| **SIEM Administration** | Manual Elastic Stack deployment - authentication, TLS, log forwarding pipelines |
| **Adversary Emulation** | MITRE ATT&CK-mapped attack simulation (Atomic Red Team) |
| **Web Application Security** | SQL injection and reflected XSS exploitation, payload crafting and filter bypass, backend source code review, CVSS severity rating, remediation guidance |
| **Threat Intelligence** | Threat actor research, MITRE ATT&CK mapping, Navigator layers, IOC curation and confidence rating, intelligence reporting |
| **OSINT** | Passive recon, IP/domain pivoting, threat intel enrichment |
| **Malware Analysis** | Static analysis, dynamic sandbox analysis |
<<<<<<< HEAD
| **Scripting & Automation** | Python (`re`, `requests`), Bash - log parsing, API enrichment, IOC extraction, automated reporting |
=======
| **Scripting & Automation** | Python (`re`, `requests`), Bash — log parsing, API enrichment, IOC extraction, automated reporting |
>>>>>>> e21b33947f910d94d1f3bd5d281d7942720bc67e
| **Reporting** | Case documentation, executive summaries, IOC tables |

---

## Tools

| Category | Tools |
|---|---|
| **SIEM & Log Management** | Splunk, Elastic Stack (ELK), Wazuh |
| **Network Analysis** | Wireshark, Zeek, Suricata, tcpdump |
| **Endpoint & Forensics** | Volatility, Autopsy, FTK Imager, Sysinternals Suite (Sysmon, ProcDump) |
<<<<<<< HEAD
| **Attack Simulation** | Atomic Red Team, Evil-WinRM, Hydra |
=======
| **Attack Simulation** | Atomic Red Team, Evil-WinRM |
>>>>>>> e21b33947f910d94d1f3bd5d281d7942720bc67e
| **Threat Intel** | VirusTotal, AlienVault OTX, AbuseIPDB, MISP, Shodan, MITRE ATT&CK Navigator |
| **Vulnerability & Scanning** | Nmap, Nessus, OpenVAS |
| **Web Application Testing** | DVWA |
| **Operating Systems** | Kali Linux, Ubuntu Server, Windows Server 2019, Windows 10/11 |
| **Virtualization** | VMware Workstation Pro, VirtualBox |

---

## Certifications

| Certification | Issuer | Status | Date |
|---|---|---|---|
| CC | ISC2 | `Passed` | 6 August |

---

## Home Lab

My home lab spans two physical machines and runs on VMware Workstation Pro and VirtualBox, depending on the project.

**Current setup:**

- **Attacker machine:** Kali Linux (bare metal laptop) - used as a genuinely separate attacker device, not a VM on the same hypervisor as the targets
- **Hypervisor host:** Windows 11 Pro desktop, running target/analysis VMs (Windows 11, Windows Server, Ubuntu Server/Desktop)
- **SIEM:** Self-hosted, manually configured Elastic Stack (Elasticsearch + Kibana) - not an all-in-one distro

The lab is designed to simulate realistic enterprise scenarios including SIEM operations, endpoint telemetry engineering, active directory environments, web server deployments, and attacker-defender exercises.

<!-- > [Link to Lab Architecture Diagram - optional] -->

---

## Featured Projects

### 🔴 Malware Analysis / Incident Response

<table>
<tr>
<td width="60%">

#### [Emotet Epoch 4 - App Installer Phishing Investigation](./projects/emotet-epoch4-appinstaller/)

A phishing email led a victim to a spoofed Adobe installer page that abused the Windows `ms-appinstaller` protocol, dropping an Emotet Epoch 4 payload that established C2 communication and persisted via registry modification - investigated end-to-end from the original `.eml` through full packet capture analysis.

**Artifacts:** Phishing Email (.eml) · Packet Capture (.pcap) · Malicious .appinstaller/.appxbundle · IOC Table

</td>
<td width="40%" align="center">

![](https://img.shields.io/badge/-Email%20Analysis-da3633?style=flat-square)
![](https://img.shields.io/badge/-Network%20Traffic%20Analysis-da3633?style=flat-square)
![](https://img.shields.io/badge/-IOC%20Extraction-da3633?style=flat-square)
![](https://img.shields.io/badge/-Wireshark-da3633?style=flat-square)

**Status:** `Complete`

</td>
</tr>
</table>

### 🟣 Threat Intelligence

<table>
<tr>
<td width="60%">

<<<<<<< HEAD
#### [LockBit 3.0 - Ransomware Threat Intelligence Report](./projects/lockbit3-threat-intel-report/)
=======
#### [LockBit 3.0 — Ransomware Threat Intelligence Report](./projects/lockbit3-threat-intel-report/)
>>>>>>> e21b33947f910d94d1f3bd5d281d7942720bc67e

Researched the LockBit 3.0 (LockBit Black) ransomware-as-a-service operation from public sources, mapped 21 techniques from the joint FBI/CISA advisory to MITRE ATT&CK with source-based confidence ratings, curated 64 indicators of compromise, and wrote a 2-page threat intelligence report with detection and mitigation recommendations.

**Artifacts:** Threat Intelligence Report (PDF/MD) · MITRE ATT&CK Navigator Layer (JSON) · IOC List (CSV)

</td>
<td width="40%" align="center">

![](https://img.shields.io/badge/-Threat%20Intelligence-8957e5?style=flat-square)
![](https://img.shields.io/badge/-MITRE%20ATT%26CK%20Mapping-8957e5?style=flat-square)
![](https://img.shields.io/badge/-IOC%20Curation-8957e5?style=flat-square)
![](https://img.shields.io/badge/-ATT%26CK%20Navigator-8957e5?style=flat-square)

**Status:** `Complete`

</td>
</tr>
</table>

### 🟠 Web Application Security

<table>
<tr>
<td width="60%">

<<<<<<< HEAD
#### [DVWA - SQL Injection & Reflected XSS Exploitation](./projects/dvwa-sqli-xss/)

Exploited SQL injection and reflected XSS in a local DVWA instance at low and medium security - extracting user password hashes with UNION-based injection and session cookies with script injection - then read the backend code to show how each medium-level defence can be bypassed, and documented impact, remediation and CVSS severity for both.
=======
#### [DVWA — SQL Injection & Reflected XSS Exploitation](./projects/dvwa-sqli-xss/)

Exploited SQL injection and reflected XSS in a local DVWA instance at low and medium security — extracting user password hashes with UNION-based injection and session cookies with script injection — then read the backend code to show how each medium-level defence can be bypassed, and documented impact, remediation and CVSS severity for both.
>>>>>>> e21b33947f910d94d1f3bd5d281d7942720bc67e

**Artifacts:** SQL Injection Report · Reflected XSS Report · Annotated Screenshots · Remediation Notes

</td>
<td width="40%" align="center">

![](https://img.shields.io/badge/-SQL%20Injection-f0883e?style=flat-square)
![](https://img.shields.io/badge/-Reflected%20XSS-f0883e?style=flat-square)
![](https://img.shields.io/badge/-Web%20App%20Security-f0883e?style=flat-square)
![](https://img.shields.io/badge/-DVWA-f0883e?style=flat-square)

**Status:** `Complete`

</td>
</tr>
</table>

### 🟢 Network Detection & Traffic Analysis

<table>
<tr>
<td width="60%">

<<<<<<< HEAD
#### [Nmap SYN Scan Detection - Network Reconnaissance Investigation](./projects/nmap-synscan-detection/)

Captured and manually triaged a TCP SYN scan against a lab target at the packet level - no IDS/IPS deployed - fingerprinting the scan via TCP flag behavior and timing, cross-validating findings against Nmap tool output, and documenting the results as a SOC incident report.
=======
#### [Nmap SYN Scan Detection — Network Reconnaissance Investigation](./projects/nmap-synscan-detection/)

Captured and manually triaged a TCP SYN scan against a lab target at the packet level — no IDS/IPS deployed — fingerprinting the scan via TCP flag behavior and timing, cross-validating findings against Nmap tool output, and documenting the results as a SOC incident report.
>>>>>>> e21b33947f910d94d1f3bd5d281d7942720bc67e

**Artifacts:** Packet Capture (.pcap) · Nmap Output · SOC Incident Report

</td>
<td width="40%" align="center">

![](https://img.shields.io/badge/-Packet%20Analysis-238636?style=flat-square)
![](https://img.shields.io/badge/-Alert%20Triage-238636?style=flat-square)
![](https://img.shields.io/badge/-Wireshark-238636?style=flat-square)
![](https://img.shields.io/badge/-Scapy-238636?style=flat-square)

**Status:** `Complete`

</td>
</tr>
</table>

### 🟡 Security Automation & Scripting

<table>
<tr>
<td width="60%">

<<<<<<< HEAD
#### [Automated Log Analyzer - Python Log Parsing & AbuseIPDB Enrichment](./tools/log_analyzer/)
=======
#### [Automated Log Analyzer — Python Log Parsing & AbuseIPDB Enrichment](./tools/log_analyzer/)
>>>>>>> e21b33947f910d94d1f3bd5d281d7942720bc67e

A Python tool that parses web server access logs with regex, profiles every client IP by request volume, paths, and status codes, enriches busy IPs against the AbuseIPDB API, and writes a `MALICIOUS` / `CLEAN` verdict report in CSV and JSON. Includes an offline demo mode that simulates threat intel responses to show normal vs. malicious output.

**Artifacts:** Python Script · Offline Test/Demo · Sample CSV & JSON Reports · README

</td>
<td width="40%" align="center">

![](https://img.shields.io/badge/-Python-d29922?style=flat-square)
![](https://img.shields.io/badge/-Log%20Analysis-d29922?style=flat-square)
![](https://img.shields.io/badge/-Threat%20Intel%20Enrichment-d29922?style=flat-square)
![](https://img.shields.io/badge/-AbuseIPDB%20API-d29922?style=flat-square)

**Status:** `Complete`

</td>
</tr>
</table>

---

## Featured Labs

### 🔵 SIEM & Detection Engineering

<table>
<tr>
<td width="60%">

#### [SOC Home Lab - Custom ELK Stack, Sysmon Telemetry & Credential Dumping Detection](./labs/soc-home-lab-elk-sysmon/)

Built a self-hosted SIEM from scratch (Elasticsearch/Kibana, hand-configured - not an all-in-one distro), instrumented a Windows endpoint with Sysmon, and executed a real cross-machine credential-dumping attack (T1003.001) from a separate bare-metal Kali attacker. Built a custom detection rule that isolates the attack by access-mask value, plus a supporting dashboard.

**Artifacts:** Detection Rule (KQL) · Kibana Dashboard · Documented Troubleshooting Log · MITRE ATT&CK Mapping

</td>
<td width="40%" align="center">

![](https://img.shields.io/badge/-SIEM%20Administration-1f6feb?style=flat-square)
![](https://img.shields.io/badge/-Detection%20Engineering-1f6feb?style=flat-square)
![](https://img.shields.io/badge/-Sysmon-1f6feb?style=flat-square)
![](https://img.shields.io/badge/-Atomic%20Red%20Team-1f6feb?style=flat-square)
![](https://img.shields.io/badge/-Elastic%20Stack-1f6feb?style=flat-square)

**Status:** `Complete`

</td>
</tr>
</table>

<table>
<tr>
<td width="60%">

#### [Wazuh SOC Home Lab - SIEM Build, Suricata IDS Integration & Attack Detection](./labs/wazuh-soc-home-lab/)

Built a self-hosted Wazuh 5.0.0 SIEM across three VMware VMs, integrated Suricata as a network IDS with a custom detection rule, then ran an Nmap reconnaissance scan and an SSH brute force attack from a separate Kali Purple attacker VM. Both were detected, confirmed against raw logs, and mapped to MITRE ATT&CK, with a disabled integration and a legacy rule ID mismatch diagnosed and documented along the way.

**Artifacts:** Investigation Report · Lab Architecture Diagram · IOC List (CSV) · Exported Findings (JSON) · Troubleshooting Log

</td>
<td width="40%" align="center">

![](https://img.shields.io/badge/-Wazuh-1f6feb?style=flat-square)
![](https://img.shields.io/badge/-Suricata-1f6feb?style=flat-square)
![](https://img.shields.io/badge/-SIEM%20Deployment-1f6feb?style=flat-square)
![](https://img.shields.io/badge/-MITRE%20ATT%26CK%20Mapping-1f6feb?style=flat-square)

**Status:** `Complete`

</td>
</tr>
</table>

<!-- ## Writeups
---

| Title | Platform | Category | Link |
|---|---|---|---|
| [Writeup Title] | TryHackMe / HTB / PicoCTF | [SOC / Forensics / Web] | [Link] |
| [Writeup Title] | [Platform] | [Category] | [Link] | -->

---

## Frameworks & Standards Applied

| Framework | Applied In |
|---|---|
<<<<<<< HEAD
| [OWASP](https://owasp.org) | DVWA - SQL Injection & Reflected XSS Exploitation |
| [MITRE ATT&CK](https://attack.mitre.org/) | Emotet Epoch 4 - App Installer Phishing Investigation; LockBit 3.0 - Ransomware Threat Intelligence Report (21 techniques); SOC Home Lab (T1021.006, T1003.001); Nmap SYN Scan Detection (T1046); Wazuh SOC Home Lab (T1041, T1048, T1110) |
<!-- | [NIST Cybersecurity Framework (CSF)](https://www.nist.gov/cyberframework) | [Project name(s)] |
| [NIST SP 800-61 Rev. 2](https://csrc.nist.gov/publications/detail/sp/800-61/rev-2/final) - Incident Handling | Emotet Epoch 4 - App Installer Phishing Investigation |
=======
| [OWASP](https://owasp.org) | DVWA — SQL Injection & Reflected XSS Exploitation |
| [MITRE ATT&CK](https://attack.mitre.org/) | Emotet Epoch 4 — App Installer Phishing Investigation; LockBit 3.0 — Ransomware Threat Intelligence Report (21 techniques); SOC Home Lab (T1021.006, T1003.001); Nmap SYN Scan Detection (T1046) |
<!-- | [NIST Cybersecurity Framework (CSF)](https://www.nist.gov/cyberframework) | [Project name(s)] |
| [NIST SP 800-61 Rev. 2](https://csrc.nist.gov/publications/detail/sp/800-61/rev-2/final) — Incident Handling | Emotet Epoch 4 — App Installer Phishing Investigation |
>>>>>>> e21b33947f910d94d1f3bd5d281d7942720bc67e
| [CIS Controls v8](https://www.cisecurity.org/controls/) | [Project name(s)] | -->

---

## Repository Structure

```
portfolio/
├── README.md                  ← You are here
├── labs/
│   ├── soc-home-lab-elk-sysmon/
│   │   ├── readme.md           ← Lab overview
│   │   ├── report.md           ← Full build report (setup, config, troubleshooting)
│   │   ├── incident_report.md  ← Condensed detection/attack simulation writeup
│   │   └── screenshots/
│   └── wazuh-soc-home-lab/
│       ├── readme.md           ← Lab overview
│       ├── report.md           ← Full investigation report
│       ├── iocs.csv            ← Indicator of compromise list
│       ├── ssh_brute_force.json
│       ├── suricata_alert.json
│       └── screenshots/
├── projects/
│   ├── dvwa-sqli-xss/
│   │   ├── readme.md          ← Project overview
│   │   ├── sqli-report.md     ← SQL injection report (low and medium)
│   │   ├── xss-report.md      ← Reflected XSS report (low and medium)
│   │   └── screenshots/
│   ├── emotet-epoch4-appinstaller/
│   │   ├── readme.md          ← Project overview
│   │   ├── report.md          ← Full technical report
│   │   └── screenshots/
│   ├── lockbit3-threat-intel-report/
│   │   ├── readme.md          ← Project overview
│   │   ├── report.md          ← Full threat intelligence report (+ report.pdf)
│   │   ├── attack-navigator/  ← MITRE ATT&CK Navigator layer (layer.json)
│   │   ├── iocs/              ← IOC list (iocs.csv)
│   │   └── screenshots/
│   └── nmap-synscan-detection/
│       ├── readme.md          ← Project overview
│       ├── SOC_Incident_Report.md  ← Full SOC incident report
│       ├── captures/
│       └── screenshots/
└── tools/
    └── log_analyzer/
        ├── README.md          ← Tool overview and run instructions
        ├── log_analyzer.py    ← Main tool
        ├── test_report.py     ← Offline demo/test
        ├── sample_access.log
        └── report/            ← Sample CSV/JSON output
```

> Start with any project, lab, or tool's `readme.md` before opening the technical documents.

---

## How to Navigate This Repo

Every project, lab, and tool directory contains its own `readme.md` that explains:
- What the project/lab is and why it was built
- The scenario or context (company, threat, environment)
- The framework or methodology applied
- A guide to reading the files in that directory

<<<<<<< HEAD
**Projects** are investigation-style deliverables (e.g. incident analysis from provided evidence). **Labs** are infrastructure-build exercises - standing up tooling, instrumenting systems, and building detection from scratch. **Tools** are standalone scripts that automate analyst workflows (see `tools/log_analyzer/`).
=======
**Projects** are investigation-style deliverables (e.g. incident analysis from provided evidence). **Labs** are infrastructure-build exercises — standing up tooling, instrumenting systems, and building detection from scratch. **Tools** are standalone scripts that automate analyst workflows (see `tools/log_analyzer/`).
>>>>>>> e21b33947f910d94d1f3bd5d281d7942720bc67e

---

## Connect

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/dipesh-sapkota-740b5612b/)

---

<div align="center">

*All projects documented here were conducted in isolated lab environments for educational purposes.*

</div>
