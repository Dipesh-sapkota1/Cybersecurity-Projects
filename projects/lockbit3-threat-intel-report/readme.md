# LockBit 3.0 — Ransomware Threat Intelligence Report

> A threat intelligence investigation of the LockBit 3.0 (LockBit Black) ransomware-as-a-service operation: researching its timeline and victims, mapping 21 techniques to MITRE ATT&CK, building a Navigator layer, curating an IOC list and writing a 2-page report.


## Summary

LockBit 3.0 is the third generation of a ransomware-as-a-service (RaaS) operation that was the most prolific ransomware brand in the world until an international law-enforcement disruption in February 2024. This project researches the LockBit 3.0 period from public sources, maps the behaviour documented in the joint FBI/CISA/MS-ISAC advisory AA23-075A to MITRE ATT&CK, and turns it into a threat intelligence report with detection and mitigation recommendations, a Navigator layer and an IOC list. Every technique carries a confidence rating based on how many sources support it.


## Scenario

A threat intelligence assignment: research a real-world ransomware operation, map its behaviour to MITRE ATT&CK and write an analyst-style report. LockBit 3.0 was chosen because it is recent enough for its mitigations to stay relevant, yet old enough to have extensive public evidence.

- **Environment:** Desk research only — public advisories, vendor reports and MITRE data. No malware was detonated or handled.
- **Trigger:** Portfolio project: *Threat Intelligence Report — Ransomware Attack Analysis*
- **Scope:** LockBit 3.0 (March 2022 – February 2024 core period), with later developments (LockBit 4.0 and 5.0) noted for context


## Goals

What this investigation aimed to determine:

- [x] Research the attack timeline and the organizations affected
- [x] Identify at least 8 MITRE ATT&CK techniques used (21 mapped)
- [x] List the available IOCs (IPs, domains, file hashes and host artifacts) with source and confidence
- [x] Write a 2-page threat intelligence report
- [x] Export a MITRE ATT&CK Navigator layer file (JSON)


## Skills Demonstrated

- Threat intelligence research and source evaluation (primary advisory, second source, MITRE cross-check)
- MITRE ATT&CK mapping and Navigator layer authoring
- IOC extraction, defanging, and confidence rating
- Detection and mitigation recommendations tied back to ATT&CK techniques
- Intelligence report writing with analyst confidence statements


## Tools Used

| Tool | Purpose |
|---|---|
| CISA / FBI / MS-ISAC advisories (AA23-075A, AA23-165A) | Primary source for TTPs, timeline and host-based IOCs |
| MITRE ATT&CK website | Technique lookup and cross-check against the LockBit 3.0 software page (S1202) |
| MITRE ATT&CK Navigator | Built and exported the technique layer (JSON) |
| ProvenData blog | Second-source check of the ATT&CK mapping; source of the file hashes and IP in the IOC list |
| CSV / spreadsheet | Technique table and IOC list |
| Markdown | Report authoring and export to PDF |


## Technologies & Platforms

- **Operating Systems:** Windows (the platform targeted by LockBit 3.0, per MITRE)
- **Network:** Not applicable — desk research, no lab network or detonation
- **Logs/Evidence:** Public government advisories, vendor threat reports, MITRE ATT&CK data, public IOC pages
- **Platform:** GitHub


## Project Structure

```
lockbit3-threat-intel-report/
├── readme.md                       ← This file — project overview
├── report.md                       ← Full threat intelligence report
├── report.pdf                      ← PDF version of the report
├── attack-navigator/
│   └── layer.json                  ← MITRE ATT&CK Navigator layer
├── iocs/
│   └── iocs.csv                    ← IOC list (type, value, description, source, first_seen, confidence)
└── screenshots/
```


## Key Outcomes

- **21 techniques** were mapped from AA23-075A and rated with a simple rule: **High** (CISA plus a second source) for 9 rows, **Medium** (CISA plus MITRE S1202) for 5, **Low** (CISA only) for 6
- Initial access varies by affiliate — exposed RDP, valid accounts and public-facing applications are all documented. Drive-by compromise and phishing, which CISA also lists, were excluded because no second source corroborated them
- Source discrepancies were recorded rather than hidden: MITRE lists SMB for lateral movement where CISA lists the Splashtop remote-desktop tool, and technique IDs differ between ATT&CK v12 (used by the advisory) and v20
- The IOC list holds **64 indicators** (40 host and network artifacts, 6 file-sharing domains, 14 dual-use tools, 3 file hashes, 1 IP). CISA published no IPs or hashes for LockBit 3.0, because its payload is encrypted with a password and each build can have a different hash, so behavioural indicators age better than hashes
- Detection priorities were chosen with reasons: external-service and valid-account logons first, then the shadow-copy deletion plus service-stop cluster, then exfiltration to cloud storage for the earliest warning


## Screenshots



**Figure 5.1 — MITRE ATT&CK Navigator layer showing the 21 mapped techniques, colored by confidence**

![Navigator layer](./screenshots/navigator-layer.png)

**Figure 6.1 — IOC list with type, source, first-seen date and confidence**

![IOC list](./screenshots/ioc-list.png)



## Diagram

```mermaid
flowchart LR
    A["Initial access: exposed RDP, valid accounts, public-facing apps"] --> B["Execution and privilege escalation"]
    B --> C["Credential dumping and discovery"]
    C --> D["Lateral movement"]
    D --> E["Exfiltration to cloud storage"]
    E --> F["Disable defenses, delete logs"]
    F --> G["Delete shadow copies, stop services"]
    G --> H["Encrypt data, drop ransom note"]
```

> *Diagram: The typical LockBit 3.0 attack chain as documented in AA23-075A. The steps before encryption are where defenders get their best chance to detect and stop an intrusion.*


## Full Report

The complete report — including timeline, affected organizations, the ATT&CK mapping with confidence ratings, IOC summary, and detection and mitigation recommendations — is in [`report.md`](./report.md) ([PDF](./report.pdf)). The IOC list is in [`iocs/iocs.csv`](./iocs/iocs.csv) and the Navigator layer is in [`attack-navigator/layer.json`](./attack-navigator/layer.json).
