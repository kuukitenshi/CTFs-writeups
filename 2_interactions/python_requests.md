# Challenge `Python requests` writeup

## Vulnerability
- This challenge does not exploit a vulnerability in the traditional sense, rather, it demonstrates how an HTTP service that maintains state through session cookies can be fully automated. By interacting programmatically with the stateful API endpoints (`/hello`, `/more`, `/finish`) using an HTTP client such as `requests.Session()`, the session cookie is preserved across requests, allowing the entire game logic to be automated and the target value to be reached far faster than any human could, bypassing the manual nature of the challenge.
- Highlights how HTTP cookies are used to maintain state between requests, how REST APIs can be automated through the requests library, and how workflows intended for step-by-step user interaction can be programmatically controlled from start to finish. 
- Since the server only verifies whether the accumulated value matches the target when the `/finish` endpoint is called, there is no server‑side mechanism to prevent automation, meaning nothing stops an attacker from continuously sending scripted calls to `/more`.

## Where
- The vulnerability is observable across the three game API endpoints:
    - `/hello` – returns the initial game state and sets the session cookie
    - `/more` – adds a random integer (positive or negative) to the current value
    - `/finish` – checks whether the current value matches the target and returns the flag

## Impact
- Automation completely bypasses the intended difficulty of the challenge. By using `requests.Session()` to maintain the game state via cookies, an attacker can rapidly interact with the API and reach the target value far faster than a human. 
- This demonstrates how stateful HTTP workflows can be automated, how session-based logic can be manipulated programmatically, and how similar techniques could be used in real scenarios to bypass rate limits, brute-force stateful processes, or accelerate multi-step operations that rely on manual interaction.

## NOTE
- The use of `requests.Session()` is crucial, as it handles the cookies with the game state and persists them across multiple requests (`/hello`, `/more`, `/finish`), simulating a single, stateful user interaction.
- The automation replaces the need for any browser-based manual interaction.
- The flag revealed during exploitation was:
```
SSof{Learning_python_requests_is_a_good_complement_to_ZAP}
```

## Steps to reproduce
1. Build the base URL of the target service: `http://mustard.stt.rnl.tecnico.ulisboa.pt:25053`

2. Send an initial GET request to the base URL (`/hello`) using a `requests.Session()` to establish a session and retrieve the target value and the initial current value. Also, the server sets a session cookie at this point.

3. Parse the response body to extract the target value and the current value.

4. Iteratively send GET requests to the `/more` endpoint, ensuring each request uses the same session object so the cookie (game state and user) is preserved.

5. Update the local current value by parsing the number added by the `/more` response.

6. Repeat step 4 until the local current value is equal to or greater than the extracted target value.

7. Send a final GET request to the `/finish` endpoint using the same session to submit the winning game state and retrieve the flag.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.


[(POC)](scripts/python_requests.py)
