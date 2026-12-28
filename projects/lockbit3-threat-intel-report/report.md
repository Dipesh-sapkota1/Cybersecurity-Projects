# Threat Intelligence Report: LockBit 3.0 (LockBit Black) Ransomware

Prepared for: Dipesh Sapkota | Date: 4 December 2026 | TLP: CLEAR | Version 1.0 | Scope: LockBit 3.0 (Mar 2022 - Feb 2024 core period; later developments noted)

## 1. Executive Summary

LockBit 3.0 (LockBit Black) is the third generation of a ransomware-as-a-service (RaaS) operation that, until a law-enforcement disruption in February 2024, was the most prolific ransomware brand in the world [5][6]. Independent affiliates rented the malware and infrastructure, so intrusions varied, but FBI analysis published in March 2023 shows a consistent pattern: gain entry through exposed remote access (notably RDP) or stolen credentials, steal data to cloud storage, then delete recovery options and encrypt [1]. Victims included the UK's Royal Mail, Japan's largest port and the US arm of a major Chinese bank [7][8][14]. Most of the chain can be interrupted before encryption by securing remote access with phishing-resistant MFA, patching internet-facing systems, segmenting networks, keeping offline immutable backups and alerting on the pre-encryption behaviours mapped below. LockBit returned in 2025 as LockBit 5.0, so these lessons remain current [11][12].

## 2. Threat Overview

| Field | Detail |
|---|---|
| **Name / aliases** | LockBit 3.0, LockBit Black [1][3] |
| **Type** | RaaS, successor to LockBit 2.0 (Red) and the original LockBit; code similarities to BlackMatter and BlackCat [1]. A sibling build, LockBit Green, reused Conti source code (Jan 2023) [2] |
| **First observed** | Emerged March 2022 [2]; MITRE records use since at least June 2022 [3] |
| **Platforms** | Windows for 3.0 Black [3]; an ESXi/Linux locker existed from October 2021 [2] |
| **Motivation** | Financial; double extortion (encrypt data and threaten to publish stolen data) [1][10] |
| **Attribution** | Core operators ("LockBitSupp") are described as Russia-linked [15]; the malware skips systems using a defined list of languages, including Romanian (Moldova), Arabic (Syria) and Tatar (Russia) [1]. Confidence: moderate for the core group, low for any single intrusion, because the affiliate model and the Sep 2022 builder leak mean not every 3.0 attack is run by the core group [1][2] |

## 3. Attack Timeline

| Date | Event | Source |
|---|---|---|
| Sep 2019 - Jan 2020 | ABCD ransomware (LockBit's predecessor) first seen; LockBit name appears on Russian-language cybercrime forums | [2] |
| Jun 2021 | LockBit 2.0 (Red) released with the built-in StealBit exfiltration tool | [2] |
| Mar 2022 | LockBit 3.0 (Black) emerges; RaaS in use since at least June 2022 | [2][3] |
| Sep 2022 | 3.0 builder leaked; actors outside LockBit can now generate 3.0 ransomware | [2] |
| Jan 2023 | LockBit Green (Conti code) appears; Royal Mail international exports disrupted | [2][8][14] |
| Mar 2023 | FBI, CISA and MS-ISAC publish AA23-075A; its IOCs are current as of March 2023 | [1] |
| Jul 2023 | Port of Nagoya (Japan) hit on 4 July; cargo operations delayed | [8][14] |
| Oct - Nov 2023 | Boeing parts and distribution unit hit, data later leaked; ICBC Financial Services (US) hit on 8 Nov, disrupting Treasury trade clearing | [7][9][14] |
| 19-20 Feb 2024 | Operation Cronos (NCA, FBI, 10 countries) takes over LockBit infrastructure; over 1,000 decryption keys recovered; 2 arrests | [5][6] |
| Dec 2024 - Feb 2025 | LockBit 4.0 announced (Dec) and made available to affiliates (Feb) | [13] |
| Sep 2025 | LockBit 5.0 announced, covering Windows, Linux and ESXi | [11] |
| Q1 2026 | 163 victims claimed on the leak site, fourth among ransomware groups | [12] |

## 4. Affected Organizations and Impact

- **Scale:** Secureworks counted over 2,350 victims named on LockBit's leak site across 112 countries between Sep 2020 and Dec 2023, across all versions [10]. The US Justice Department put the total at roughly 1,000 victims and more than $100 million in ransom demands (as reported by Bloomberg) [8], and the NCA says LockBit caused about a quarter of ransomware attacks in 2023-24 [5].
- **Notable 3.0-era victims:** Royal Mail (international exports halted; an $80 million demand was reported) [8][14]; Port of Nagoya, Japan's biggest port [8][14]; Boeing's parts and distribution business, which did not pay and had data leaked, with flight safety reported unaffected [9][14]; ICBC Financial Services in the US, where some Treasury trades had to be settled by physically carrying a USB drive [7].
- **Caveat:** leak-site counts are the group's own claims, and impact ranged from minor to severe depending on the affiliate and victim [10].

## 5. Attack Chain and MITRE ATT&CK Mapping

Mapped from CISA AA23-075A (ATT&CK v12) [1], checked against a second source [4] and MITRE's LockBit 3.0 page S1202 (ATT&CK v20) [3]. **21 techniques** are listed. Confidence rule: **High** = CISA plus a second source; **Medium** = CISA plus MITRE S1202 only; **Low** = CISA only. The second source [4] may itself derive from CISA, so High means corroborated, not independently proven. Full layer: attack-navigator/layer.json.

| Tactic | ID | Technique | How it was used | Evidence | Conf. |
|---|---|---|---|---|---|
| Initial Access | T1133 | External Remote Services | Exposed RDP used to enter victim networks | CISA + vendor | High |
| Initial Access | T1078 | Valid Accounts | Existing accounts abused; hardcoded or compromised local admin credentials reused to spread | CISA + vendor; MITRE (.003) | High |
| Initial Access | T1190 | Exploit Public-Facing Application | Flaws in internet-facing systems exploited | CISA + vendor | High |
| Execution | T1072 | Software Deployment Tools | Chocolatey package manager used | CISA + vendor | High |
| Persistence / Priv. Esc. | T1547 | Boot or Logon Autostart Execution | Automatic logon enabled through Winlogon registry values | CISA + vendor; MITRE (.004) | High |
| Defense Evasion | T1480.001 | Execution Guardrails: Environmental Keying | Payload only decrypts and runs with the correct password argument | CISA + vendor; MITRE (T1480) | High |
| Defense Evasion | T1027 | Obfuscated Files or Information | Packed, encrypted payload; encrypted host data sent to C2 | CISA + MITRE (.002, .013) | Medium |
| Defense Evasion | T1070.004 | Indicator Removal: File Deletion | Deletes itself from disk after running | CISA + MITRE | Medium |
| Credential Access | T1003.001 | OS Credential Dumping: LSASS Memory | ProcDump used to dump LSASS | CISA only | Low |
| Discovery | T1082 | System Information Discovery | Enumerates hostname, domain, drives, shares, external storage | CISA + MITRE | Medium |
| Discovery | T1614.001 | System Language Discovery | Skips hosts whose language is on an exclusion list | CISA + MITRE | Medium |
| Discovery | T1046 | Network Service Discovery | SoftPerfect Network Scanner used to map networks | CISA only | Low |
| Lateral Movement | T1021.001 | Remote Services: RDP | Splashtop remote-desktop software used (MITRE lists SMB, T1021.002, instead) | CISA only | Low |
| Command and Control | T1071.002 | Application Layer Protocol: File Transfer | FileZilla used for C2 | CISA only | Low |
| Command and Control | T1572 | Protocol Tunnel | Plink used to automate SSH | CISA only | Low |
| Exfiltration | T1567 / T1567.002 | Exfiltration Over Web Service / to Cloud Storage | StealBit, rclone and MEGA used to steal data before encryption | CISA + vendor | High |
| Impact | T1486 | Data Encrypted for Impact | Encrypts local and remote data, skipping core system files | CISA + vendor; MITRE | High |
| Impact | T1490 | Inhibit System Recovery | Deletes volume shadow copies through WMI | CISA + vendor; MITRE | High |
| Impact | T1489 | Service Stop | Stops security, backup and database services and processes | CISA + MITRE | Medium |
| Impact | T1485 | Data Destruction | Deletes log files and empties the recycle bin | CISA only | Low |

Confidence summary: 9 High, 5 Medium, 6 Low rows.

- **Excluded:** CISA also lists Drive-by Compromise (T1189) and Phishing (T1566) for initial access; neither was corroborated, so they are not mapped here.
- **Discrepancies:** MITRE S1202 lists techniques absent from CISA's table, such as UAC bypass (T1548.002), PowerShell (T1059.001), PsExec service execution (T1569.002), SMB lateral movement (T1021.002), Safe Mode boot (T1688) and Group Policy modification (T1484.001) [3]. IDs also changed between ATT&CK v12 and v20 (for example MITRE now files Clear Windows Event Logs under T1685.005).
- **Gaps:** no evidence in the sources for Reconnaissance, Resource Development or Collection, and only one Credential Access technique. Initial access differs by affiliate, so treat the first three rows as a menu of entry routes, not a fixed sequence.

## 6. Indicators of Compromise

Source: AA23-075A, from FBI field analysis, current as of March 2023 [1]. The advisory publishes **no IP addresses and no file hashes**; its IOCs are behavioural and host-based. iocs/iocs.csv holds **64 indicators**: 40 host and network artifacts (flags, registry, paths, services, C2 pattern), 6 file-sharing domains, 14 tools, and 3 file hashes plus 1 IP taken from the second source [4]. Domains and IPs are defanged.

- **Why no hashes:** the payload is encrypted with a password-derived key, so each build can carry a unique hash and signature-based detection may fail [1]. Hash lists age quickly.
- **Durable vs disposable:** command-line flags, the mutex pattern and the ransom note name are the most specific (High); registry and Group Policy changes, service kill lists and paths are shared with other malware or admin activity (Medium); file-sharing domains and tools are legitimate and abused (Low).
- **Caveats:** the data is more than three years old and the leaked builder means these artifacts can appear in intrusions that are not the core LockBit group. Advisory artifacts have no first-seen date, so the advisory's date is used. Two hashes were first seen in Dec 2024 and Jan 2025, after Cronos, so they may be later builds.

## 7. Detection and Mitigation Recommendations

| Techniques | Detect | Prevent |
|---|---|---|
| T1133, T1078, T1190 | Alert on external RDP/VPN logons, off-hours or new-location logins and new admin accounts | No internet-exposed RDP; phishing-resistant MFA; patch known exploited vulnerabilities; audit admin accounts |
| T1003.001, T1021.001 | Process access to LSASS (ProcDump, Mimikatz); remote-access tools such as Splashtop that the business does not use | Application allow-listing; least privilege; just-in-time admin access |
| T1567.002, T1071.002, T1572 | Large outbound transfers; rclone or MEGA activity; traffic to the file-sharing domains in the IOC list | Egress filtering; block unneeded file-sharing and tunneling tools; network traffic monitoring |
| T1547, T1480.001, T1027 | Winlogon AutoAdminLogon changes; dllhost.exe launched with the elevated COM GUID; the LockBit command-line flags | EDR with behavioural rules; restrict command-line and scripting use where practical |
| T1490, T1489, T1485 | WMI Win32_ShadowCopy deletes; many backup, SQL and security services stopping at once; event log clearing; Defender or firewall policy changes | Offline, immutable, tested backups; network segmentation |
| T1486 | Mass file renames, ransom note <ID>.README.txt, wallpaper change | Tested recovery plan and incident response playbook |

- **Priority detections (analyst assessment):** (1) external-service and valid-account logons, because every chain starts there; (2) the shadow copy deletion plus service-stop cluster, which is high fidelity but usually arrives close to encryption; (3) exfiltration to cloud storage, which gives the earliest warning and happens before encryption [1].
- **Respond:** isolate affected hosts early, preserve evidence, check backups and report to the FBI or CISA [1]. The agencies do not encourage paying [1]. Operation Cronos recovered over 1,000 decryption keys, and the NCA invited victims to contact it [5].

## 8. Conclusion and Analyst Assessment

LockBit 3.0 shows that an affiliate model makes signatures a weak defence and behaviours a strong one: tools, entry routes and timing varied, but the pre-encryption steps (remote access or stolen credentials, credential theft, exfiltration, shadow copy deletion, service stops) repeated. Defenders get their best chance in the hours before encryption. The 2024 takedown hurt LockBit but did not end it: rebuilt as LockBit 4.0 and 5.0, it claimed 163 victims in Q1 2026 [12][13]. **Analyst confidence: moderate.** The technique list rests on one government dataset from March 2023 and a second source that may not be independent, and several techniques are single-source. A stronger version of this report would add vendor incident-response reports for the Low-confidence rows.

## 9. References

[1] FBI, CISA, MS-ISAC. #StopRansomware: LockBit 3.0, AA23-075A (16 Mar 2023). <https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-075a>  
[2] CISA et al. Understanding Ransomware Threat Actors: LockBit, AA23-165A (14 Jun 2023). <https://www.cisa.gov/sites/default/files/2023-06/aa23-165a_understanding_TA_LockBit_0.pdf>  
[3] MITRE ATT&CK. LockBit 3.0, software S1202 (v20). <https://attack.mitre.org/software/S1202>  
[4] ProvenData. LockBit 3.0 ransomware (ATT&CK mapping section); second source. <https://www.provendata.com/blog/lockbit3-ransomware>  
[5] UK National Crime Agency. Operation Cronos. <https://nationalcrimeagency.gov.uk/the-nca-announces-the-disruption-of-lockbit-with-operation-cronos>  
[6] World Economic Forum. LockBit and Operation Cronos (Feb 2024). <https://www.weforum.org/stories/cybersecurity/lockbit-ransomware-operation-cronos-cybercrime/>  
[7] SC Media. LockBit takes credit for ransomware attack on US subsidiary of Chinese bank (Nov 2023). <https://scworld.com/news/lockbit-takes-credit-for-ransomware-attack-on-us-subsidiary-of-chinese-bank>  
[8] Bloomberg. Behind ICBC hack is gang for hire that holds systems hostage (10 Nov 2023). <https://uk.finance.yahoo.com/news/behind-icbc-hack-gang-hire-040420668.html>  
[9] Reuters. Explainer: What is Lockbit? (Nov 2023). <https://www.aol.com/amphtml/explainer-lockbit-digital-extortion-gang-234121533.html>  
[10] Secureworks via Sophos. LockBit in action. <https://www.sophos.com/en-gb/blog/lockbit-in-action>  
[11] Check Point Research. LockBit returns and it already has victims (Sep 2025). <https://blog.checkpoint.com/research/lockbit-returns-and-it-already-has-victims/>  
[12] Check Point Research. The State of Ransomware, Q1 2026 (11 May 2026). <https://research.checkpoint.com/?p=32977>  
[13] Arete. LockBit 5.0: the RaaS that refuses to go away. <https://areteir.com/resources/lockbit-5-0-ransomware-threat-resurgence>  
[14] LeMagIT. Cronos: l'operation dont LockBit ne s'est que partiellement relevé. <https://www.lemagit.fr/article/Cronos-loperation-dont-LockBit-ne-sest-que-partiellement-et-laborieusement-releve>  
[15] TechCrunch. US, UK authorities claim seizure of LockBit's leak site (20 Feb 2024). <https://techcrunch.com/2024/02/20/us-uk-authorities-claim-seizure-of-lockbit-ransomware-gangs-dark-web-leak-site/amp>  

All sources accessed December 2026.
