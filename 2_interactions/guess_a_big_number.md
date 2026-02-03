# Challenge `Guess a BIG number` writeup

## Vulnerability
- The vulnerability exploited in this challenge is a brute-force / enumeration-prone endpoint.
- The server provides direct feedback (“higher”, “lower”), enabling an attacker to systematically narrow down the correct number.

## Where
- The vulnerability is located in the `/number/<guess>` endpoint.
- This endpoint accepts arbitrarily large integers and responds with: "higher" (if the guess is too low), "lower" (if the guess is too high) or the flag (when the correct number is guessed).
- Due to this explicit feedback, the endpoint becomes vulnerable to automated enumeration.

## Impact
- By exploiting this vulnerability, an attacker can make unlimited guessing attempts, sending as many requests as desired, ultimately allowing them to discover the server’s secret number through enumeration.

## NOTE
- A naive brute-force approach would work, but would be inefficient for huge numbers.So, a Binary search reduces complexity from O(N) to O(log N), making the attack very fast for huge numbers, as shown in the POC
- Importantat to notice that The server performs no behavioral detection or protections against automated guessing, like any rate-limiting, CAPTCHA, or attempt restrictions in place.
- The flag revealed during exploitation was:
```
SSof{A_little_scripting_is_all_you_need}
```

## Steps to reproduce
1. Build the base URL of the target service: `http://mustard.stt.rnl.tecnico.ulisboa.pt:23052`

2. Create a session using `requests.Session()` so that cookies are persisted between requests and the server keeps track of the guessing state.

3. Initialize the session cookie by sending a first request to the root endpoint (`/`). This sets up the server-side session used by the challenge.

4. Define the initial search range, starting with a lower bound of `0` and a very large upper bound such as `10**50`, ensuring the secret number lies within that interval.

5. Perform a binary search by repeatedly sending requests to the endpoint: `/number/<guess>`
At each iteration:  
- If the response is `"higher"`, increase the lower bound, becoming `mid+1`.
- If the response is `"lower"`, decrease the upper bound, becoming `mid-1`.
- If the response contains the flag (`SSof{...}`), the correct number has been found.

6. Stop the script once the flag is returned by the server.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.


[(POC)](scripts/guess_a_big_number.py)
