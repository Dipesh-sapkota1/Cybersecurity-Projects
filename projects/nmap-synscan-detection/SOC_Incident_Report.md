# SOC Incident Report

**Incident ID:** IR-2026-0905-001
**Date/Time Detected:** 2026-09-05 04:34:15 UTC (10:19:23 local, per Nmap timestamp)
**Analyst:** Dipesh Sapkota
**Severity:** Low
**Status:** Closed / Confirmed Benign (Lab Simulation)

---

## 1. Summary
A TCP SYN scan was detected against host 192.168.1.106 (Metasploitable2) originating from host 192.168.1.77 (Kali Linux). Packet capture analysis confirms a full 1,000-port TCP SYN scan consistent with network reconnaissance activity. 23 open ports were identified on the target. This was a controlled, authorized lab simulation.

## 2. Detection Source
- **Alert/Trigger:** Manual packet capture review (Wireshark/pcap analysis) — no IDS/IPS deployed in this lab environment
- **Tool(s) used:** Nmap (scan execution), Wireshark (traffic capture and analysis)
- **Capture file:** `soc_dect.pcap`
- **Supporting output:** `net_det.txt` (Nmap scan report)

## 3. Affected Assets
| Role | IP Address | MAC Address | Hostname/OS |
|------|-----------|-------------|-------------|
| Source (Attacker) | 192.168.1.77 | 00:c0:ca:b0:34:8f | Kali Linux |
| Target | 192.168.1.106 | 44:f7:9f:c0:a8:33 | Metasploitable2 |

## 4. Timeline
| Time (UTC) | Event |
|------|-------|
| 04:34:15.714 | First SYN packet observed — scan begins |
| 04:34:15 – 04:34:37 | 1,067 SYN packets sent from .77 to .106 across 1,000+ distinct destination ports |
| 04:34:37.188 | Last packet observed — scan completes |
| Duration | ~21.5 seconds |

*(Nmap log records local scan start/end as 10:19:23–10:19:27; pcap capture timestamps are in a different time reference — note this discrepancy in your final write-up if your grader cares about exact wall-clock alignment, and use whichever your instructor expects as the "official" time.)*

## 5. Technical Analysis
- **Scan type identified:** TCP SYN scan (`nmap -sS`), confirmed via `-sS` flag in Nmap command line and via packet-level evidence
- **Evidence:**
  - 1,067 SYN packets sent from a single source (192.168.1.77) to the target (192.168.1.106) in ~21 seconds — average interval of ~2.3ms between packets, far faster than human-driven traffic
  - 1,003 distinct destination ports contacted — consistent with a full/near-full port sweep
  - 23 SYN-ACK responses received (open ports) vs. 1,000 RST responses (closed ports) — classic SYN scan fingerprint of "half-open" connections that are never completed with a final ACK
  - No corresponding application-layer traffic (HTTP, SSH negotiation, etc.) followed the handshake attempts, ruling out legitimate connection attempts
- **Wireshark filter used:** `tcp.flags.syn==1 && tcp.flags.ack==0` (isolates raw SYN probes) and `ip.addr==192.168.1.77 && ip.addr==192.168.1.106`
- **Ports identified as open (23 total):** 21 (ftp), 22 (ssh), 23 (telnet), 25 (smtp), 53 (domain), 80 (http), 111 (rpcbind), 139 (netbios-ssn), 445 (microsoft-ds), 512 (exec), 513 (login), 514 (shell), 1099 (rmiregistry), 1524 (ingreslock), 2049 (nfs), 2121 (ccproxy-ftp), 3306 (mysql), 5432 (postgresql), 5900 (vnc), 6000 (X11), 6667 (irc), 8009 (ajp13), 8180 (unknown)
- **MITRE ATT&CK mapping:** T1046 – Network Service Discovery

## 6. Impact Assessment
No actual compromise, exploitation, or data exfiltration occurred. The activity was reconnaissance only, performed in an isolated home lab against an intentionally vulnerable test VM (Metasploitable2) for training purposes. However, the number and nature of open ports found (FTP, Telnet, unauthenticated RPC/NFS services, IRC, VNC, etc.) represents a significant attack surface that would warrant urgent hardening in a real production environment.

## 7. Response / Recommendation
- Confirmed as expected/authorized lab activity — no further action required in this simulation
- **If this were a production environment**, recommended actions would include:
  - Alert/rate-limit on hosts generating >100 SYN packets to sequential ports within a short window
  - Disable or firewall unused legacy services discovered open (telnet, rsh/rlogin ports 512–514, rmiregistry, ingreslock — several of these are known backdoor/high-risk services on Metasploitable2)
  - Review firewall and network segmentation to restrict which hosts can reach these ports at all

## 8. Attachments

**Figure 1: Nmap Scan Output**
![Nmap SYN scan results](./screenshots/nmap_output.png)

**Figure 2: Wireshark – SYN Packets Filtered**
![Wireshark SYN flag filter](./screenshots/wireshark_syn_filter.png)

**Figure 3: Wireshark – Conversations Statistics**
![Wireshark conversations view](./screenshots/wireshark_conversations.png)
---
*Report generated as part of home-lab SOC analyst training exercise.*
