# Challenge `PwnTool Sockets` writeup

## Vulnerability
- This challenge does not exploit a vulnerability itself, instead, it demonstrates how an attacker can automate a stateful, interactive network service using raw sockets (Pwntools).
- The server relies entirely on client‑provided input and performs no protections against automation, replay, or scripted brute‑force interaction.
- Because the game logic is deterministic and fully exposed to the client, it can be solved instantly through scripting.

## Where
- The game server exposes a simple text‑based network protocol:
  - The server sends the target value on connection.
  - The client may request additional random numbers by sending a `MORE` command.
  - The client completes the game by sending a `FINISH` command when the accumulated sum matches the target.
- There's no server‑side validation or anti‑automation mechanisms implemented.

## Impact
- Any user can automate the entire interaction flow, bypassing the manual nature of the challenge. 
- This shows how easily text‑based or interactive socket services can be scripted, allowing an attacker to rapidly navigate menus, send commands, and retrieve information without any human involvement. 
- It also reflects real‑world situations where attackers automate menu‑driven TCP services, telnet‑style administrative interfaces, or any system that relies on human pacing instead of proper rate‑limiting or server‑side controls.

## NOTE
- `Pwntools` simplifies all socket communication, pattern matching, and protocol handling.
- Unlike HTTP, raw TCP sockets provide no inherent rate‑limiting or state‑validation, making them especially easy to automate if the server does not implement its own safeguards.
- Text‑based protocols exposed over sockets can often be reversed simply by observing the communication flow, enabling scripted navigation of menus and automated extraction of sensitive responses.
- Automating sockets also removes timing issues, whereas a human might miss prompts or mistype commands, a script interacts deterministically and without errors.
- The flag revealed during exploitation was:
```
SSof{You_can_also_script_over_sockets}

```

## Steps to reproduce
1. Connect to the service manually using netcat `nc mustard.stt.rnl.tecnico.ulisboa.pt 25055` to observe how the server behaves, that is, to observe the initial banner, prompts, and expected commands.

2. Stablish a connection using the `pwntools` to open a raw socket.

3. Read the initial banner and extract the made a parse in order to extract the target value.

4. Repeatedly send `MORE` command, parse the values and accumulate them, until the accumulated value equals the target.

4. When both values are equals, send a `FINISH` command to get the flag.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.


[(POC)](scripts/pwntool_sockets.py)
