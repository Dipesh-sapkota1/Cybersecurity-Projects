# Executive Summary

A SQL injection vulnerability was found in the User ID input field. User-supplied text was concatenated directly into the backend SQL query, so a crafted string could change the query's structure instead of being treated as plain data. This was used to enumerate the database schema and extract every user's username and password hash.

## Environment

| Field | Value |
|---|---|
| DVWA version | 2.5 |
| Browser | Brave |
| Date | 11/17/2026 |

## Vulnerability

SQL injection happens when user input is concatenated directly into a SQL query instead of being passed as data. The database cannot tell the difference between the intended query and the attacker's injected text, so it executes both as one statement. This occurs when the application builds a query by joining strings together rather than using parameterized queries, allowing an attacker's input to alter the query's logic and structure.

### Observation -Security Level: Low

1. Entered User ID `1` and received the expected first name and surname, confirming normal behaviour.

   <figure>
     <img src="./screenshots/sqli-low-01-normal-output.png" alt="normal output">
     <figcaption>Figure 1: Expected normal behaviour.</figcaption>
   </figure>

2. Entered a single quote `'`, which caused a syntax error and revealed the database engine's version in the error message.

   <figure>
     <img src="./screenshots/sqli-low-02-syntax-error.png" alt="syntax error">
     <figcaption>Figure 2: Single quote produces a syntax error and leaks the database engine version.</figcaption>
   </figure>

3. Entered a double quote `"`, which produced no error -confirming the query is terminated with a single quote, not a double quote.

   <figure>
     <img src="./screenshots/sqli-low-03-double-quote-no-error.png" alt="no error with double quote">
     <figcaption>Figure 3: No error with a double quote, confirming the query uses single-quote string delimiters.</figcaption>
   </figure>

4. Used the payload `' UNION SELECT table_name, NULL FROM information_schema.tables WHERE table_schema=database()#` to confirm the existence of a `users` table.

   <figure>
     <img src="./screenshots/sqli-low-04-table-enumeration.png" alt="database tables enumerated">
     <figcaption>Figure 4: Enumerating database tables confirms the existence of a users table.</figcaption>
   </figure>

5. Used the boolean-based payload `1' OR '1' = '1` to list all users.

   <figure>
     <img src="./screenshots/sqli-low-05-all-users.png" alt="all users listed">
     <figcaption>Figure 5: Boolean-based payload enumerates all users.</figcaption>
   </figure>

6. Enumerated the number of columns returned by the query. The payload `' ORDER BY 1#` succeeded, but `' ORDER BY 3#` produced an "Unknown column '3'" error, confirming the query returns exactly two columns.

   <figure>
     <img src="./screenshots/sqli-low-06-column-count.png" alt="column count error">
     <figcaption>Figure 6: ORDER BY 3 fails, confirming the query returns two columns.</figcaption>
   </figure>

7. Used the payload `' UNION SELECT 'a','a'#` to confirm both columns accept string data.

   <figure>
     <img src="./screenshots/sqli-low-07-column-type.png" alt="column data type confirmed as string">
     <figcaption>Figure 7: Both columns accept string values.</figcaption>
   </figure>

8. Used the UNION-based payload `' UNION SELECT user, password FROM users#` to extract every username and its unsalted MD5 password hash.

   <figure>
     <img src="./screenshots/sqli-low-08-credentials-extracted.png" alt="user credentials extracted">
     <figcaption>Figure 8: Usernames and unsalted MD5 password hashes extracted via UNION-based injection.</figcaption>
   </figure>

### Observation -Security Level: Medium

1. Selected a User ID from the dropdown and received the expected normal output.

   <figure>
     <img src="./screenshots/sqli-medium-01-normal-output.png" alt="normal output at medium security">
     <figcaption>Figure 9: Normal output at medium security.</figcaption>
   </figure>

2. Submitted a single quote to test for the vulnerability. This produced a syntax error and showed the quote had been escaped, rather than being rejected outright.

   <figure>
     <img src="./screenshots/sqli-medium-02-syntax-error.png" alt="syntax error with escaped quote">
     <figcaption>Figure 10: Syntax error with the single quote character escaped.</figcaption>
   </figure>

3. Reviewed the source code and found it uses the PHP function `mysqli_real_escape_string`, which only escapes special characters such as `'`, `"`, `\`, and `\n`.

   <figure>
     <img src="./screenshots/sqli-medium-03-escape-function-doc.png" alt="mysqli_real_escape_string documentation">
     <figcaption>Figure 11: Documentation showing the limited set of characters this function escapes.</figcaption>
   </figure>

4. Since the escaped characters are quote-based, a payload using no special characters at all -`id=1 OR 1=1&Submit=Submit` -bypassed the filter entirely and returned data for every user.

   <figure>
     <img src="./screenshots/sqli-medium-04-exploit-no-quotes.png" alt="exploit without special characters">
     <figcaption>Figure 12: Enumerating users with a payload that uses no escaped characters.</figcaption>
   </figure>

5. Submitted `1 ORDER BY 2#`, which succeeded, and `1 ORDER BY 3#`, which produced an "Unknown column '3'" error - confirming the query returns two columns, as at low security.
 <figure>
     <img src="./screenshots/sqli-medium-05-column-count.png" alt="column count confirmed">
     <figcaption>Figure 13: ORDER BY confirms the query returns two columns.</figcaption>
   </figure>
   <figure>
     <img src="./screenshots/sqli-medium-06-column-count-error.png" alt="column count error">
     <figcaption>Figure 14: Error message at column 3 confirms the column count.</figcaption>
   </figure>
  
6. Used the payload `1 UNION SELECT user, password FROM users#` to extract usernames and MD5 password hashes, the same result as at low security.

   <figure>
     <img src="./screenshots/sqli-medium-07-credentials-extracted.png" alt="credentials extracted at medium security">
     <figcaption>Figure 15: Usernames and MD5 password hashes extracted at medium security.</figcaption>
   </figure>

### Security Low vs. Medium

At low security, the client sent the User ID via HTTP GET through a free-text input field, which made it trivial to inject a payload directly into the query parameter. The backend code applied no controls to prevent SQL injection, such as parameterized statements.

At medium security, the HTTP method changed from GET to POST and the input became a predefined dropdown of integer User IDs. The backend also only expected an integer value and applied the escaping function `mysqli_real_escape_string`, which escapes a limited set of special characters (`'`, `"`, `\`, `\n`). Because this escaping is limited and the application does not strictly enforce the integer type at the server, a UNION-based injection using only numeric characters still succeeded in extracting user credentials.

<figure>
  <img src="./screenshots/sqli-source-code-low.png" alt="source code at low security">
  <figcaption>Figure 16: Source code at low security -no input sanitization.</figcaption>
</figure>

<figure>
  <img src="./screenshots/sqli-source-code-medium.png" alt="source code at medium security">
  <figcaption>Figure 17: Source code at medium security -mysqli_real_escape_string applied.</figcaption>
</figure>

## Impact

1. This SQL injection allows credential theft, which a threat actor could use to impersonate a user and chain further malicious activity.
2. This leads to account compromise, exposing sensitive information, enabling data tampering, and causing loss of account access for the legitimate user.
3. In a scenario involving financial data, such as a banking application, this could lead to theft of payment card information.
4. Depending on the compromised account's privileges, a threat actor could potentially create backdoors for long-term persistence.

## Remediation

1. Use parameterized queries instead of building queries through string concatenation.
2. Use an ORM, such as Prisma or Sequelize, to abstract query logic and avoid raw, string-built queries.
3. Allow-list permitted input values.
4. Use a least-privilege database account for the application's required data access.

## Severity

`CVSS v3.1 8.1 HIGH` -High severity because compromise of confidential data such as user credentials can enable impersonation and carries legal consequences for the organization.
