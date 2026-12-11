# Executive Summary

Reflected Cross-Site Scripting (XSS) is a highly exploitable vulnerability found in the text input field used to accept a user's name as a string. The field was misused to inject a script that performed an unintended, malicious action in the victim's browser.

## Environment

| Field | Value |
|---|---|
| DVWA version | 2.5 |
| Browser | Brave |
| Date | 11/17/2026 |

## Vulnerability

Reflected XSS is an injection-based attack where a malicious URL, when clicked by a victim, sends an HTTP request whose response is reflected back into the victim's browser and executed as if it were the site's own intended script. This vulnerability results from improper input sanitization: without output encoding on the backend, text that should only be displayed as data is instead executed as code. For example, an input field meant to accept plain text is instead run as a command because the application fails to encode it before rendering it in the page.

A threat actor exploits this by crafting a malicious URL and distributing it using social engineering tactics, such as a phishing link. Because the payload is only reflected, not stored, the attack only affects users who click the malicious link -it is not persistent for other visitors.

### Observation -Security Level: Low

1. Entered text is printed red in the result section, confirming normal behaviour.

   <figure>
     <img src="./screenshots/xss-low-01-normal-output.png" alt="normal text output">
     <figcaption>Figure 1: Normal input/output behaviour.</figcaption>
   </figure>

2. Submitted the payload `<script>alert('XSS')</script>`, which executed and displayed an alert box, confirming the input is reflected without sanitization.

   <figure>
     <img src="./screenshots/xss-low-02-alert-reflected.png" alt="reflected XSS alert">
     <figcaption>Figure 2: Reflected XSS executes in the browser.</figcaption>
   </figure>

3. Submitted the elevated payload `<script>alert(document.cookie)</script>`, which displayed the victim's session cookie in the alert box.

   <figure>
     <img src="./screenshots/xss-low-03-session-cookie.png" alt="session cookie disclosed">
     <figcaption>Figure 3: Session cookie disclosed via the reflected payload.</figcaption>
   </figure>

### Observation -Security Level: Medium

1. Entered text is printed red in the result section, confirming normal behaviour.

   <figure>
     <img src="./screenshots/xss-medium-01-normal-output.png" alt="normal text output at medium security">
     <figcaption>Figure 4: Normal text output behaviour at medium security.</figcaption>
   </figure>

2. Submitted the payload `<script>alert('XSS')</script>`. The application stripped the literal `<script>` tag and printed `alert('XSS')` as plain text instead of executing it.

   <figure>
     <img src="./screenshots/xss-medium-02-tag-stripped.png" alt="script tag stripped">
     <figcaption>Figure 5: The &lt;script&gt; tag is stripped and the payload is printed as inert text.</figcaption>
   </figure>

3. Submitted the same payload with mixed-case tags, `<ScRiPt>alert('XSS')</sCrIpT>`, which executed successfully -showing that the filter's pattern matching is case-sensitive and only strips the exact lowercase tag.

   <figure>
     <img src="./screenshots/xss-medium-03-mixedcase-payload.png" alt="mixed case payload submitted">
     <figcaption>Figure 6: Mixed-case script tag submitted to bypass the filter.</figcaption>
   </figure>
<figure>
     <img src="./screenshots/xss-medium-04-mixedcase-exploit.png" alt="mixed case payload executes">
     <figcaption>Figure 7: The mixed-case payload executes, confirming the filter bypass.</figcaption>
   </figure>
   <figure>
     <img src="./screenshots/xss-medium-05-source-code-filter.png" alt="backend filter source code">
     <figcaption>Figure 8: Backend PHP replaces only the exact lowercase &lt;script&gt; tag with an empty string.</figcaption>
   </figure>

4. Submitted the elevated mixed-case payload `<ScRiPt>alert(document.cookie)</sCrIpT>`, which displayed the victim's session cookie.

   <figure>
     <img src="./screenshots/xss-medium-06-session-cookie.png" alt="session cookie disclosed via filter bypass">
     <figcaption>Figure 9: Session cookie disclosed using the mixed-case filter bypass.</figcaption>
   </figure>

### Security Low vs. Medium

At low security, no sanitization or filtering was applied to the input at all. At medium security, a basic case-sensitive pattern-matching filter strips the literal string `<script>`, but does not account for case variation, encoding, or alternate event-handler-based payloads -so it is bypassed by simply changing the letter case of the tag.

<figure>
  <img src="./screenshots/xss-source-code-low.png" alt="backend code with no sanitization">
  <figcaption>Figure 10: Backend code at low security -no input sanitization applied.</figcaption>
</figure>

<figure>
  <img src="./screenshots/xss-source-code-medium.png" alt="backend code with basic pattern matching">
  <figcaption>Figure 11: Backend code at medium security -basic, case-sensitive pattern matching only.</figcaption>
</figure>

## Impact

1. A disclosed session cookie enables session hijacking.
2. A threat actor can use the stolen session cookie to take over the user's account and perform any action the user is privileged to do.
3. This allows a threat actor to steal sensitive information, breaking confidentiality.
4. A threat actor can modify the victim's data or impersonate them to perform further malicious activity, breaking integrity.
5. If the legitimate user is locked out as a result (for example, through a password change), this also affects availability of their own account.

## Remediation

1. Apply context-based output encoding (HTML entity, JavaScript, and CSS encoding as appropriate to where the data is rendered).
2. Allow-list acceptable input instead of relying on a deny-list / pattern-matching filter.
3. Set the `HttpOnly` flag on session cookies so they cannot be read by client-side script.
4. Implement a Content Security Policy (CSP) to restrict which scripts can execute on the page.
5. Apply defense in depth, including input validation, in addition to output encoding.

## Severity

`CVSS v3.1 6.3 MEDIUM` -Depending on the asset, if exploited by a threat actor this could cause significant financial and business impact, because it can be executed remotely on almost any web platform with relatively little skill, requiring only that a victim interact with the malicious link.
