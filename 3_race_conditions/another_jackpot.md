# Challenge `Another Jackpot` writeup

## Vulnerability
- There is a race condition (Time of Check to Time of Use, TOCTTOU) that allows overwriting the session’s username with `admin` just before the password check resets it.
- The application stores the logged‑in username inside the session record, but it never verifies whether the provided username actually exists before assigning it to the session.
- During login, the server updates the session with the username before checking the password. Because these operations occur concurrently across requests, an attacker can force their session to become admin even without valid credentials, exploiting a timing gap in the session state update during the login and the jackpot retrieval.

## Where
- The vulnerability is in the `/login` endpoint, as the server updates/stores `current_session.username = username` before performing authentication `registered_user = User.query.filter_by(username=username, password=User.hash_pwd(password)).first()`. 
- If authentication fails, the server resets the username, but during this brief window, a fast concurrent request to `/jackpot` can observe the temporary `admin` username.
- The `/jackpot` endpoint is also affected, as it simply checks `current_session.username == 'admin'`, giving also the hint for the username.

## Impact
- Exploiting this race condition allows any user to impersonate an admin temporarily, granting unauthorized access to admin-only features such as retrieving the flag.
- An attacker can temporarily set their session’s username to `admin` and access the `/jackpot` route as the administrator, resulting in unauthorized access to the admin‑only rewards, disclosure of the priviliged information, and practical temporary privilege escalation at the application level.

## NOTE
- However, no persistent privilege is gained, the window is enough to leak some privileged information.
- Flooding the server with alternating `/login` and `/jackpot` requests increases the chance of catching the `admin` session state.
- The flag obtained during exploitation was:
```
SSof{There_was_never_an_admin_user}
```

## Steps to reproduce
1. Start a session with the server accessing the URL `http://mustard.stt.rnl.tecnico.ulisboa.pt:25652`, in ordder to initialise a session and receive the session cookie. This cookie will be reused by both threads, allowing them to race on the same server-side session.

2. Create a thread that continuously submits login attempts using an `admin` username, and some password, e.g `admin`. Even though no admin user exists, the vulnerable `/login` endpoint temporarily writes `admin` into the session before checking the password, so repeatedly forcing the session username, briefly it will become `admin`.

3. Simultaneously spam `/jackpot` requests in another thread, if  the `/jackpot` call is processed during the tiny moment where the session (`session.username`) was set to `admin` (just before the login code resets it), the flag is returned.

4. Run both threads in parallel until the `/jackpot` thread detects a flag pattern.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.


[(POC)](scripts/another_jackpot.py)
