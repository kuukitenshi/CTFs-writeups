# Challenge `Secure by Design` writeup

## Vulnerability
- The application relies on a client-side cookie named `user` to determine the user's privileges. Instead of protecting this information, the server simply stores a Base64-encoded string (e.g., `fake-admin`) and assumes it is secure.  
- Base64 provides no confidentiality or integrity, meaning an attacker can decode, modify, and re-encode the value to impersonate another user. This leads to a privilege escalation vulnerability caused by trusting unvalidated client-side data.

## Where
- The vulnerability is in the `user` cookie. If you try with `admin` in the textbox for the nickname, the provided value for the cookie is `ZmFrZS1hZG1pbg==`, that is a base64 encoding of `fake-admin`.
- By replacing this value with the Base64 encoding of `admin` (`YWRtaW4=`), the attacker gains admin privileges, as the server accepts this value without integrity checks or validation.

## Impact
- By manipulating the cookie, an attacker can escalate their privileges and access admin-only functionality.
- It allows an attacker to escalate privileges by tampering with an unprotected cookie, effectively bypassing access control because the server blindly trusts Base64‑encoded privilege data. Since there is no server‑side validation, the attacker can forge user privileges and impersonate higher‑level roles. 
- This highlights a real‑world security risk: relying on simple encoding instead of secure, verifiable tokens leaves applications vulnerable to manipulation and unauthorized access.

## NOTE
- Base64 is not a security mechanism, as anyone can decode or alter it, reflecting the common security mistake of assume that Base64 provides protection.
- Sensitive roles should never be stored on the client without cryptographic protection.
- Some server-side validation is necessary to prevent these vulnerabilities.
- The flag revealed during exploitation was:
```
SSof{Base64_encoding_is_not_a_protection}
```

## Steps to reproduce
1. Acess the base URL in the browser: `http://mustard.stt.rnl.tecnico.ulisboa.pt:25056`

2. Inspect the `user` cookie using browser developer tools: `Developer Tools > Storage > Cookies`

3. Decode the cookie value from Base64: `ZmFrZS1hZG1pbg==` (`fake-admin`), in order to identify the structure of the cookie.

4. Replace it with the Base64-encoded version of `admin` (`YWRtaW4=`).

5. Refresh the page using the modified cookie.

6. The server interprets the forged value as an admin user and reveals the flag.

### or using a script
1. Build the base URL of the target service: `http://mustard.stt.rnl.tecnico.ulisboa.pt:25056`

2. Creates a persistent HTTP session using `requests.Session()` so requests behave like a single browser session.

3. Creates a custom cookie, where it manually sets the user cookie to the Base64‑encoded string `YWRtaW4=` (which decodes to admin).

4. Sends a GET request to the server’s root endpoint `/`, attaching the forged cookie.

5. Receives the server response, which trusts the cookie value without validation and therefore treats the client as an admin, and get the flag.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.


[(POC)](scripts/secure_by_design.py)
