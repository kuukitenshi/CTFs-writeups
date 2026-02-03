# Challenge `Python requests Again` writeup

## Vulnerability
- This challenge does not expose an actually vulnerability, instead, it demonstrates how a stateful HTTP service that relies on session cookies to track game progress can be trivially automated.  
- By crafting and controlling the cookies manually (`user` and `remaining_tries`), an attacker can fully manipulate the server-side session and repeatedly interact with the `/more` endpoint until the required score is reached, without respecting the gameplay's restriction of a single attempt.
- Since the server blindly trusts the cookie values and only verifies whether the accumulated value matches the target at the `/finish` endpoint, nothing prevents full automation or cookie tampering.

## Where
- The weakness appears across the endpoints:
   - `/more` - adds a random integer (positive or negative) to the user's current value, but performs no integrity check on session cookies.
   - `/finish` - only checks whether the current value equals the target and returns the flag, ignoring whether tries or state were legitimately obtained.
   - Cookie handling - the server fully trusts user‑supplied cookies (`user`, `remaining_tries`) without validation or protection.

## Impact
- Automation on interacting with HTTP cookies programmatically, completely bypasses the intended mechanics by allowing unlimited attempts and direct session manipulation, allowing the attacker to:
   - Reset or forge cookies to bypass game limitations (1 attempt restriction)
   - Spam `/more` requests until the target is reached  
   - Complete the challenge automatically  
   - Exploit the server’s reliance on client-side state  
- This could be used in real scenarios to bypass quotas, rate limits, or business-logic controls in systems that improperly trust client-managed cookies.

## NOTE
- The exploit relies on the fact that cookies are trusted by the server, with no integrity checks.  
- `requests.Session()` is used for convenience, but the core exploit is cookie forgery.  
- The server enforces a single try through the `remaining_tries` cookie.
- We can conclude that client-side verification is not secure.
- The flag revealed during exploitation was:
```
SSof{Client_side_validation_is_a_big_NO}
```

## Steps to reproduce
1. Build the base URL of the target service: `http://mustard.stt.rnl.tecnico.ulisboa.pt:25054`

2. Create a `requests.Session()` and perform an initial GET to initialise session state.

3. Initially, forge the required cookies:  
   - `user`  
   - `remaining_tries`

4. Perform repeated GET requests to `/more`, resetting the `remaining_tries` cookie each time, to keep the 1 try validation.

5. Parse the target value and current value from the response.

6. Continue calling `/more` until both values match.

7. Call `/finish` with the forged cookies to retrieve the flag.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.


[(POC)](scripts/python_requests_again.py)
