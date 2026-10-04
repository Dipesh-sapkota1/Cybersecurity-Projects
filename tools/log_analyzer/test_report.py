"""Offline demo / test for log_analyzer.py.

No API key and no internet needed: AbuseIPDB responses are faked so you can
see exactly what a CLEAN vs MALICIOUS report looks like.

Run:  python test_report.py
"""

import sys
from pathlib import Path
from unittest import mock

import log_analyzer as la

BASE_DIR = Path(__file__).resolve().parent
DEMO_LOG = BASE_DIR / "demo_access.log"
DEMO_CSV = BASE_DIR / "report" / "demo_report.csv"
DEMO_JSON = BASE_DIR / "report" / "demo_report.json"

# Fake AbuseIPDB confidence scores (documentation IP ranges, not real hosts)
FAKE_SCORES = {
    "192.0.2.10": 0,        # normal visitor
    "192.0.2.25": 3,        # normal visitor
    "198.51.100.77": 50,    # exactly on the threshold -> MALICIOUS
    "198.51.100.23": 87,    # wp-admin / xmlrpc scanner
    "203.0.113.45": 100,    # login brute force + .env probing
}
EXPECTED_MALICIOUS = {"198.51.100.77", "198.51.100.23", "203.0.113.45"}


def line(ip, method, path, status, ua="Mozilla/5.0"):
    return (f'{ip} - - [03/Oct/2026:10:15:32 +0000] "{method} {path} HTTP/1.1" '
            f'{status} 512 "-" "{ua}"')


def build_demo_log():
    rows = []
    # Normal users: browsing, all 200s
    for p in ["/", "/about", "/products", "/contact", "/", "/blog"]:
        rows.append(line("192.0.2.10", "GET", p, "200"))
    for p in ["/", "/products", "/cart", "/checkout", "/"]:
        rows.append(line("192.0.2.25", "GET", p, "200"))
    # Brute force + sensitive file probing
    rows.append(line("203.0.113.45", "GET", "/admin", "403", "curl/8.4"))
    rows.append(line("203.0.113.45", "GET", "/wp-admin", "404", "curl/8.4"))
    for _ in range(3):
        rows.append(line("203.0.113.45", "GET", "/.env", "404", "curl/8.4"))
    for _ in range(5):
        rows.append(line("203.0.113.45", "POST", "/login", "401", "python-requests/2.31"))
    # Scanner
    for p in ["/wp-login.php", "/xmlrpc.php", "/wp-admin", "/phpmyadmin", "/.git/config", "/backup.zip"]:
        rows.append(line("198.51.100.23", "GET", p, "404", "Nikto"))
    # Borderline
    for p in ["/", "/login", "/login", "/admin", "/robots.txt"]:
        rows.append(line("198.51.100.77", "GET", p, "200"))
    # Under CHECK_THRESHOLD -> never sent to the API
    rows.append(line("192.0.2.99", "GET", "/", "200"))
    rows.append(line("192.0.2.99", "GET", "/about", "200"))
    # Garbage line -> skipped by the parser
    rows.append("this is not a valid log line")
    DEMO_LOG.write_text("\n".join(rows) + "\n", encoding="utf-8")


class FakeResponse:
    status_code = 200

    def __init__(self, score):
        self._score = score

    def raise_for_status(self):
        pass

    def json(self):
        return {"data": {"abuseConfidenceScore": self._score}}


def fake_get(url, params=None, **kwargs):
    return FakeResponse(FAKE_SCORES[params["ipAddress"]])


def main():
    build_demo_log()
    entries = la.parse_log(DEMO_LOG)
    ips = la.ip_freq(entries)

    with mock.patch.object(la.requests, "get", side_effect=fake_get), \
         mock.patch.object(la.time, "sleep"):
        summary = la.check_ip(ips)

    la.write_reports(summary, DEMO_CSV, DEMO_JSON)

    print(f"{'IP':<16}{'REQUESTS':<10}{'SCORE':<8}VERDICT")
    print("-" * 46)
    for r in summary:
        v = "MALICIOUS" if r["verdict"] else "CLEAN"
        print(f"{r['ip']:<16}{r['request']:<10}{r['score']:<8}{v}")

    got = {r["ip"] for r in summary if r["verdict"]}
    checked = {r["ip"] for r in summary}
    assert got == EXPECTED_MALICIOUS, f"malicious mismatch: {got}"
    assert "192.0.2.99" not in checked, "low-volume IP should be skipped"
    print(f"\n[PASS] {len(got)} MALICIOUS / {len(checked) - len(got)} CLEAN, "
          f"1 IP skipped (< {la.CHECK_THRESHOLD} requests)")
    print(f"[+] {DEMO_CSV.relative_to(BASE_DIR)}\n[+] {DEMO_JSON.relative_to(BASE_DIR)}")


if __name__ == "__main__":
    sys.exit(main())
