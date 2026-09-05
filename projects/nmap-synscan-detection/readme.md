# Nmap SYN Scan Detection — Network Reconnaissance Investigation

> A TCP SYN scan against a lab target was captured at the packet level and investigated as if it were an alert escalated to a SOC analyst, tracing scan behavior from raw packets to a full detection report.

---

## Summary

A simulated reconnaissance scan was run against a Metasploitable2 target from a Kali attacker host. The full scan was captured in Wireshark and manually triaged — no IDS/IPS was deployed — to identify the scan signature at the packet level, correlate it against the Nmap output, and produce a SOC-style incident report as if the traffic had triggered an alert.

---

## Scenario

As the analyst, I was handed a packet capture and told a host on the network was behaving unusually. Rather than relying on an automated alert (no IDS/IPS was configured in this lab), I manually reviewed the capture to determine what activity occurred, characterize it, and document findings in a format suitable for escalation.

- **Environment:** Isolated home lab — Kali Linux (attacker) and Metasploitable2 (target) on the same lab network
- **Trigger:** Manual packet capture review (self-generated traffic, used to simulate alert investigation)
- **Scope:** Single attacker host (192.168.1.77), single target host (192.168.1.106), ~21.5 seconds of scan traffic (2,125 packets)

---

## Goals

What this investigation aimed to determine:

- [x] Confirm the scan technique used (SYN scan vs. connect scan vs. other)
- [x] Identify the scan signature at the packet level (flags, timing, port spread)
- [x] Correlate packet-level findings against the Nmap tool output
- [x] Document findings in a SOC incident report format, including MITRE ATT&CK mapping

---

## Skills Demonstrated

- Packet-level traffic analysis and protocol inspection
- TCP flag analysis (SYN/SYN-ACK/RST) to fingerprint scan behavior
- Correlating tool output (Nmap) against raw capture evidence
- Manual alert triage in the absence of an automated detection stack
- Incident timeline reconstruction and SOC-style report writing

---

## Tools Used

| Tool | Purpose |
|---|---|
| Nmap | Generated the TCP SYN scan against the target host |
| Wireshark | Captured and filtered scan traffic; identified SYN/SYN-ACK/RST patterns |
| Scapy (Python) | Programmatic pcap parsing to extract packet counts, timing deltas, and port statistics |
| Text editor | Report and documentation writing |

---

## Technologies & Platforms

- **Operating Systems:** Kali Linux (attacker), Metasploitable2 (target)
- **Network:** Single flat lab network — attacker and target on the same segment
- **Evidence:** Full packet capture (`.pcap`), Nmap scan output (`.txt`)
- **Platform:** Home lab (VirtualBox/VMware)

---

## Project Structure

```
nmap-synscan-detection/
├── README.md          ← This file — project overview
├── report.md          ← Full SOC incident report
├── captures/
│   └── soc_dect.pcap          ← Full packet capture (scan traffic only)
└── screenshots/
    ├── nmap_output.png        ← Nmap terminal output (open ports)
    ├── wireshark_syn_filter.png     ← Wireshark filtered SYN view
    └── wireshark_conversations.png  ← Wireshark Statistics → Conversations
```

---

## Key Outcomes

- Confirmed the traffic as a TCP SYN scan (`nmap -sS`): 1,067 SYN packets sent to 1,003 distinct destination ports in ~21.5 seconds, averaging ~2.3ms between packets — timing consistent with automated tooling rather than human-driven traffic
- 23 open ports identified via SYN-ACK responses, cross-validated against the Nmap scan report with a 100% match
- 1,000 RST responses confirmed closed ports, completing the scan's TCP fingerprint (half-open connections, no completed handshakes)
- Findings mapped to MITRE ATT&CK T1046 (Network Service Discovery) and documented in a SOC incident report format

---

## Screenshots

**Figure 1 — Nmap SYN scan output showing 23 open ports on the target**

![Nmap scan output](./screenshots/nmap_output.png)

**Figure 2 — Wireshark filtered view isolating SYN packets (`tcp.flags.syn==1 && tcp.flags.ack==0`)**

![Wireshark SYN filter](./screenshots/wireshark_syn_filter.png)

**Figure 3 — Wireshark Conversations view showing traffic volume between attacker and target**

![Wireshark conversations](./screenshots/wireshark_conversations.png)

---

## Full Report

The complete investigation — including timeline, technical evidence, and recommendations — is documented in [`report.md`](./report.md).
