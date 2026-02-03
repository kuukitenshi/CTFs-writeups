# Challenge `I challenge you for a race` writeup

## Vulnerability
- The program suffers from a TOCTTOU (Time of Check to Time of Use) race condition.
- It checks file access permissions using `access()`, but then later opens the file using `fopen()` without re-checking the path.
- Because the filename is user-controlled, an attacker can switch a symlink between these two operations, exploiting the timing vulnerability to read unauthorized files.

## Where
- The flaw in the `challenge` binary (`/challenge/challenge`), compiled from `read_file.c`.
- In its file, the race occurs between the `access()` call and the subsequent `fopen()`.

## Impact
- Exploiting this race condition allows an unprivileged user to read files they normally cannot access. Since the binary runs with `setuid root`, winning the race grants: read‑only privilege escalation (not a full root shell), and unauthorized access to sensitive files, including `/challenge/flag`, resulting in disclosure of protected data through root‑level file reads.
- The issue is worsened by the fact that `access()` checks permissions using the real UID instead of the EUID, while `fopen()` executes with the effective UID (root). As a result, `access()` may approve access to a harmless file, but if the attacker swaps a symlink during the race window, `fopen()` will open the target file as root, even though the real user has no permission to read it.

## NOTE
- The vulnerability exists solely because `access()` and `fopen()` are separated, and the program incorrectly assumes the filename remains unchanged between the two calls.
- Recreating the symlink with `ln -sf` is sufficient, as it replaces the existing link automatically, so there is no need to remove it first (`rm link`).
- The attack usually requires multiple attempts because the race window is extremely small.
- The flag obtained during exploitation was:
```
SSof{Time_of_Check_Time_of_Use_or_toctou_racing_ftw}
```

## Steps to reproduce
1. Get the SSH credentials with the format `user:password`.

2. Connect via ssh to the server with `ssh user@mustard.stt.rnl.tecnico.ulisboa.pt -p 25651` and insert the ssh password.

3. Check permissions running `ls -la`, where we can observe that `/challenge/` is read‑only, and `/tmp/` is writable but cannot be listed, therefore, `/tmp` is the only place where its possible to create files.
- command output:
```
SSof_26@573f423fe652:/$ ls -la
total 92
drwxr-xr-x  78 root root  4096 Nov 24 12:11 .
drwxr-xr-x  78 root root  4096 Nov 24 12:11 ..
-rwxr-xr-x   1 root root     0 Nov 24 11:06 .dockerenv
drwxr-xr-x   2 root root  4096 Dec 12  2021 bin
drwxr-xr-x   2 root root  4096 Apr 24  2018 boot
drwxr-xr-x   2 root root  4096 Nov 24 10:49 challenge
drwxr-xr-x   5 root root   340 Nov 24 11:06 dev
drwxr-xr-x  67 root root  4096 Nov 24 11:06 etc
drwxr-xr-x   2 root root  4096 Apr 24  2018 home
drwxr-xr-x  14 root root  4096 Dec 12  2021 lib
drwxr-xr-x   2 root root  4096 Sep 30  2021 lib64
drwxr-xr-x   2 root root  4096 Sep 30  2021 media
drwxr-xr-x   2 root root  4096 Sep 30  2021 mnt
drwxr-xr-x   2 root root  4096 Sep 30  2021 opt
dr-xr-xr-x 861 root root     0 Nov 24 11:06 proc
drwx------   2 root root  4096 Sep 30  2021 root
drwxr-xr-x  11 root root  4096 Nov 24 19:59 run
drwxr-xr-x   2 root root  4096 Dec 12  2021 sbin
drwxr-xr-x   2 root root  4096 Sep 30  2021 srv
dr-xr-xr-x  13 root root     0 Nov 24 11:06 sys
drwxrwx-wt  63 root root 20480 Nov 24 20:00 tmp
drwxr-xr-x  22 root root  4096 Dec 13  2021 usr
drwxr-xr-x  33 root root  4096 Nov 24 12:58 var
```

4. Create a working directory inside `/tmp` with a random name, in order to dont match with other accessing the same machine: `mkdir /tmp/luna`.

5. In another terminal, upload the exploit script (from the local machine):
`SSof_26@mustard.stt.rnl.tecnico.ulisboa.pt:/tmp/luna/`

6. Make the script executable and run it:
``` 
cd /tmp/luna
chmod +x i_challenge_you_for_a_race.sh
./i_challenge_you_for_a_race.sh
```

- The script first creates two files, `temp`, a harmless readable file, and `out.txt`, which will store the program’s output. 
- Inside a loop, it repeatedly performs the race condition, seting the symlink link to point to temp, then immediately runs the vulnerable `/challenge/challenge` binary in the background. 
- Right after launching it, the script replaces the symlink so it points to `/challenge/flag` instead.
- If the swap happens between the program’s `access()` and `fopen()`, the flag is read and appended to `out.txt`. 
- The loop continues until the flag pattern is detected, after which the script prints the extracted flag.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.


[(POC)](scripts/i_challenge_you_for_a_race.sh)
