# Challenge `Pickles in a seri(al)ous race` writeup

## Vulnerability
- The vulnerability is a combination of a race condition (TOCTTOU - Time of Check to Time of Use) and Remote Code Execution (RCE) through Python’s `pickle` deserialization.
- The server switches between `CLASSY` (pickle‑based) and `FREE` (raw write) modes while using the same user directory. By opening two sessions with the same username, an attacker can access both modes concurrently.
- While `CLASSY` mode uses `pickle.loads()` to read notes, which deserializes untrusted input, `FREE` mode allows arbitrary bytes to be written to the note file, creating timing window where the attacker can overwrite a note with a malicious pickle payload right before the `CLASSY` session deserializes it.

## Where
- The vulnerability stems from how the service handles the `FREE` and `CLASSY` modes within the same user directory located at `/tmp/notes/<sha256(username)>`. 
- `CLASSY` mode uses `pickle.loads()` to deserialize note contents, meaning it executes any object provided to it. At the same time, `FREE` mode allows arbitrary raw bytes to be written directly to note files. Because both modes rely on the same underlying files and there is no verification or isolation between them, deserializing a note in `CLASSY` mode becomes dangerous when the note contents can be overwritten by another session.
- Additionally, the directory is only reset when switching modes via the `check_mode` function, but once two sessions have entered their respective modes, they continue operating on the same directory without synchronization. By opening two sessions with the same username, an attacker can force one into `CLASSY` mode and the other into `FREE` mode. This enables a race condition where the attacker overwrites a note with a malicious pickle payload immediately before `CLASSY` mode reads it, resulting in unsafe deserialization and remote code execution (RCE).

## Impact
- Exploiting this flaw results in full Remote Code Execution (RCE) on the challenge server. 
- By combining arbitrary file writes in `FREE` mode with unsafe pickle deserialization in `CLASSY` mode, and leveraging two concurrent sessions that share the same user directory, an attacker can execute system commands on the server (RCE). 
- This allows complete exploration of the filesystem, access to restricted files (including the challenge flag), and full control of the challenge environment through a simple timing‑based concurrency attack.

## NOTE
- No hints were required.
- The exploit relies purely on observing how both modes operate independently once selected, and how pickle can be abused for RCE when deserializing attacker‑controlled data.
- While the server prevents mode sharing by deleting notes when switching modes, this restriction only applies during mode selection, allowing an attacker to bypass the restriction and exploit the `pickle` module for remote code execution.
- The flag obtained during exploitation was:
```
SSof{It_is_alwasy_an_easy_race_with_Pickles_RCE}
```

## Steps to reproduce
1. Connect using `nc mustard.stt.rnl.tecnico.ulisboa.pt 25653` and observe the program’s behavior.

2. Analyze the server’s code to understand that `CLASSY` notes are serialized with pickle, `FREE` notes are stored as raw bytes, and switching modes resets the user directory.

3. Open two simultaneous socket connections to the service using the same username, ensuring both sessions operate in the same `/tmp/notes/<hash>` directory.

4. In the one session, lets call it A, choose `CLASSY Read` mode, so the server will call `pickle.loads()` when reading a note.

5. In the other session, B, choose `FREE Write` mode. This bypasses directory resets because both sessions have already selected their modes.

6. In Session B (`FREE`), create and write a malicious pickle payload (using `pickle.dumps()`) to execute a system command (to run a bash, in this case) when deserialized.

7. Trigger the race condition by overwriting the note in Session B (`FREE`) immediately before Session A (`CLASSY`) reads it. When Session A reads the note, `pickle.loads()` deserializes the payload and executes the injected command (RCE).

8. With RCE achieved, run the command `grep -R "SSof{.*}" ~` to locate and read the flag. This will give as an output `/home/ctf/flag:SSof{It_is_alwasy_an_easy_race_with_Pickles_RCE}`, where we can observe the path where the flag was located, as well as the flag itself.

9. Terminate the connection with `Ctrl+C` or wait for the server to kill the process after ~10 seconds.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.


[(POC)](scripts/pickles_in_a_seri(al)ous_race.py)
