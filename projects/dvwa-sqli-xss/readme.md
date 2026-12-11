# DVWA — SQL Injection & Reflected XSS Exploitation

> Hands-on exploitation of SQL injection and reflected cross-site scripting in a local DVWA instance at low and medium security levels, documented with evidence, impact analysis, remediation and severity ratings.

---

## Summary

Two classic web application vulnerabilities were exploited in the Damn Vulnerable Web Application (DVWA). A SQL injection in the User ID field was escalated from a syntax error to full extraction of usernames and unsalted MD5 password hashes, and a reflected XSS in the name field was used to run script in the browser and display the session cookie. Each flaw was tested at **low** and **medium** security, so the report also shows what the medium-level defences actually do, and how each one can still be bypassed. Impact, remediation and a CVSS severity are documented for both.

---

## Scenario

A web application security exercise: complete the SQL Injection and XSS (Reflected) modules in DVWA, document each exploit with screenshots, and explain the impact.

- **Environment:** DVWA 2.5 on a local XAMPP server (Windows), tested in the Brave browser. Isolated local lab, no external targets
- **Trigger:** Assigned exercises on SQL injection and reflected XSS (tested 17 November 2026)
- **Scope:** Two vulnerability classes (SQL injection, reflected XSS) at two security levels (low, medium)

---

## Goals

What this investigation aimed to determine:

- [x] Find and exploit the SQL injection in the User ID field at low and medium security
- [x] Find and exploit the reflected XSS in the name field at low and medium security
- [x] Explain why each vulnerability exists by reading the backend source code
- [x] Show how the medium-level defences fall short and how they can be bypassed
- [x] Document impact, remediation and severity for each finding

---

## Skills Demonstrated

- Manual web application vulnerability testing (SQL injection and reflected XSS)
- Payload crafting: error-based probing, boolean-based and UNION-based injection, case-variation filter bypass
- Source code review comparing low and medium security implementations
- Impact analysis and CVSS severity scoring
- Remediation guidance (parameterized queries, output encoding, HttpOnly cookies, input allow-listing)
- Technical report writing with annotated evidence

---

## Tools Used

| Tool | Purpose |
|---|---|
| DVWA 2.5 | Intentionally vulnerable target application with selectable security levels |
| XAMPP (Apache, MySQL, PHP) | Local web server and database hosting DVWA |
| Brave browser | Submitting payloads and observing responses |
| DVWA "View Source" | Reviewing the backend PHP for each security level |
| Markdown | Report writing with embedded screenshots |

---

## Technologies & Platforms

- **Operating Systems:** Windows (XAMPP host)
- **Network:** Localhost only, no external network access required
- **Logs/Evidence:** Browser screenshots, application error messages, DVWA backend source code
- **Platform:** Local lab (XAMPP)

---

## Project Structure

```
dvwa-sqli-xss/
├── readme.md          ← This file — project overview
├── sqli_report.md     ← SQL injection report (low and medium)
├── xss_report.md      ← Reflected XSS report (low and medium)
└── screenshots/
```

---

## Key Outcomes

- **SQL injection, low:** A single quote produced a syntax error that revealed the database engine, `' OR '1'='1` listed every user, and a UNION-based payload returned usernames and **unsalted MD5 password hashes** from the `users` table
- **SQL injection, medium:** The input became a dropdown sent by POST and the backend used `mysqli_real_escape_string`, which only escapes quote-type characters. A numeric payload with no quotes (`1 OR 1=1`) and a UNION query still extracted the same credentials. Escaping is not a substitute for parameterized queries
- **Reflected XSS, low:** `<script>alert(document.cookie)</script>` ran in the browser and displayed the session cookie, which is enough for session hijacking
- **Reflected XSS, medium:** A filter stripped the lowercase `<script>` tag, but the case-sensitive pattern match was bypassed with a mixed-case tag (`<ScRiPt>`), which again exposed the session cookie
- **Severity:** SQL injection rated CVSS v3 8.1 (High); reflected XSS rated CVSS v3.1 6.3 (Medium)
- **Remediation:** Parameterized queries, allow-listed input and least-privilege database accounts for SQL injection; context-based output encoding, HttpOnly cookies and layered input validation for XSS

---

## Screenshots

**Figure 1.1 - Low security SQL injection: UNION-based payload returning usernames and MD5 password hashes**

![SQL injection credentials, low security](./screenshots/sqli-low-08-credentials-extracted.png)

**Figure 1.2 - Medium security SQL injection: the same credentials extracted despite quote escaping**

![SQL injection credentials, medium security](./screenshots/sqli-medium-07-credentials-extracted.png)

**Figure 2.1 - Low security reflected XSS: session cookie displayed in an alert**

![Reflected XSS session cookie, low security](./screenshots/xss-low-03-session-cookie.png)

**Figure 2.2 - Medium security reflected XSS: mixed-case script tag bypassing the filter**

![Reflected XSS filter bypass, medium security](./screenshots/xss-medium-04-mixedcase-exploit.png)

---

## Diagram

```mermaid
flowchart LR
    A["Single quote: syntax error and database engine leak"] --> B["Confirm string context"]
    B --> C["ORDER BY: query returns 2 columns"]
    C --> D["UNION SELECT 'a','a': both columns are strings"]
    D --> E["UNION SELECT user, password FROM users"]
    E --> F["Usernames and unsalted MD5 hashes"]
```

> *Diagram: The SQL injection workflow used at low security, from probing the input to extracting credentials. The same UNION technique worked at medium security once the quote-based steps were replaced with numeric payloads.*

---

## Full Reports

The complete write-ups, including the vulnerability explanation, step-by-step observations, low versus medium comparison, impact and remediation, are in [`sqli_report.md`](./sqli_report.md) and [`xss_report.md`](./xss_report.md).
