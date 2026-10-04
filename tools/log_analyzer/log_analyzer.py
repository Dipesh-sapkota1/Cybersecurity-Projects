"""Automated Log Analyzer Tool.

Reads an Apache/Nginx "combined" access log, counts requests per IP, checks
busy IPs against AbuseIPDB, and writes a CSV + JSON report.
"""

import csv
import ipaddress
import json
import logging
import os
import re
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------------- config ----
BASE_DIR = Path(__file__).resolve().parent
LOG_FILE_IN = BASE_DIR / "sample_access.log"
LOG_FILE_OUT = BASE_DIR / "app.log"
REPORT_DIR = BASE_DIR / "report"
CSV_REPORT = REPORT_DIR / "report.csv"
JSON_REPORT = REPORT_DIR / "report.json"

FLAG_THRESHOLD = 50   # AbuseIPDB confidence score >= this -> MALICIOUS
CHECK_THRESHOLD = 5   # only IPs with >= this many requests are queried
ABUSEIPDB_URL = "https://api.abuseipdb.com/api/v2/check"
API_KEY = os.getenv("API_KEY")  

successful_requests = 0
failed_requests = 0

logging.basicConfig(
    level=logging.INFO,
    filename=LOG_FILE_OUT,
    filemode="a",
    encoding="utf-8",
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger("http")

headers = {
    "Key": API_KEY,
    "Accept": "application/json",
}

pattern = re.compile(
    r"(?P<ip>\S+) "
    r"(?P<ident>\S+) "
    r"(?P<user>\S+) "
    r"\[(?P<time>[^\]]+)\] "
    r'"(?P<method>\S+) (?P<path>\S+) (?P<protocol>[^"]+)" '
    r"(?P<status>\d{3}) "
    r"(?P<size>\d+|-) "
    r'"(?P<referrer>[^"]*)" '
    r'"(?P<user_agent>[^"]*)"'
)


# --------------------------------------------------------------- helpers ----
def is_valid_ip(value):
    """Return True only for real IPv4/IPv6 addresses (rejects junk input)."""
    try:
        ipaddress.ip_address(value)
        return True
    except ValueError:
        return False


def parse_log(log_path):
    """Read the log file and return a list of parsed entries (dicts)."""
    entries = []
    skipped = 0
    try:
        with open(log_path, "r", encoding="utf-8", errors="replace") as lf:
            for line in lf:
                m = pattern.match(line)
                if m:
                    entries.append(m.groupdict())
                else:
                    skipped += 1
    except FileNotFoundError as err:
        logger.error(f"File not found: {err}")
        print(f"[!] Log file not found: {log_path}")
        return []
    if skipped:
        logger.warning(f"Skipped {skipped} unparsable log line(s)")
    return entries


# Aggregate data
def ip_freq(entries):
    ips = {}
    for item in entries:
        if is_valid_ip(item["ip"]):
            ip = item["ip"]
            if ip not in ips:
                ips[ip] = {
                    "ip": ip,
                    "path": [item["method"] + item["path"]],
                    "status": [item["status"]],
                    "request": 1,
                }
            else:
                ips[ip]["request"] += 1
                ips[ip]["status"].append(item["status"])
                ips[ip]["path"].append(item["method"] + item["path"])

    return ips.values()


# Check ip reputation
def check_ip(ips):
    global successful_requests
    global failed_requests
    ip_details = []
    for ip in ips:
        response = None
        req_freq = int(ip["request"])
        if req_freq >= CHECK_THRESHOLD:
            try:
                response = requests.get(
                    ABUSEIPDB_URL,
                    params={
                        "ipAddress": ip["ip"],
                        "maxAgeInDays": "90",
                        "verbose": "",
                    },
                    headers=headers,
                    timeout=10,
                )
                response.raise_for_status()
                if response.status_code == 200:
                    successful_requests += 1
                    result = response.json()
                    data = result["data"]
                    verdict = data["abuseConfidenceScore"] >= FLAG_THRESHOLD
                    ip_details.append({
                        "ip": ip["ip"],
                        "path": ip["path"],
                        "status": ip["status"],
                        "request": ip["request"],
                        "score": data["abuseConfidenceScore"],
                        "verdict": verdict,
                    })
            except requests.exceptions.Timeout:
                failed_requests += 1
                logger.exception("Connection Timeout")

            except requests.exceptions.ConnectionError:
                failed_requests += 1
                logger.exception("Connection Error")

            except requests.exceptions.HTTPError as err:
                failed_requests += 1
                # 401 bad key, 403 forbidden, 404 not found,
                # 429 rate limit hit, 500 server error, etc.
                logger.error(f"HTTP Error: {err.response.status_code} for {ip['ip']}")

            except requests.exceptions.RequestException as err:
                failed_requests += 1
                logger.exception(f"Unexpected Error: {err}")

            time.sleep(0.5)  # be polite to the free-tier API
    return ip_details


def write_reports(ip_summary, csv_path=CSV_REPORT, json_path=JSON_REPORT):
    """Write the CSV (summary) and JSON (full detail) reports."""
    csv_path, json_path = Path(csv_path), Path(json_path)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.parent.mkdir(parents=True, exist_ok=True)

    # ..... CSV: ip, request, score, verdict (MALICIOUS / CLEAN) ..........
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ip", "request", "score", "verdict"])
        for item in ip_summary:
            verdict = "MALICIOUS" if item["verdict"] else "CLEAN"
            writer.writerow([item["ip"], item["request"], item["score"], verdict])

    # ....... JSON: same structure as dict ................................
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(ip_summary, f, indent=4)


def main():
    if not API_KEY:
        logger.error("API_KEY is not set (create a .env file)")
        print("[!] API_KEY not found. Copy .env.example to .env and add your key.")
        sys.exit(1)

    entries = parse_log(LOG_FILE_IN)
    ips = ip_freq(entries)
    ip_summary = check_ip(ips)
    write_reports(ip_summary)

    flagged = sum(1 for i in ip_summary if i["verdict"])
    print(f"[+] Parsed {len(entries)} log lines")
    print(f"[+] AbuseIPDB lookups: {successful_requests} ok, {failed_requests} failed")
    print(f"[+] {len(ip_summary)} IPs reported, {flagged} MALICIOUS")
    print(f"[+] Reports written to {REPORT_DIR}")


if __name__ == "__main__":
    main()
