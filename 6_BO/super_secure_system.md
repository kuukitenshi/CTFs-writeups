# Challenge `Super Secure System` Writeup

## Vulnerability
- The program is vulnerable to a **Buffer Overflow** due to the use of the unsafe `strcpy()` function, which does not perform bounds checking, allowing more data to be copied than the destination buffer can hold (32 bytes).
- This results in a stack-based buffer overflow, enabling the overwrite of adjacent stack data.

## Where
- The vulnerability is located in the `check_password()` function, more specifically in the local variable `buffer` that is a char array of 32 bytes on the stack.
- The overflow of `buffer` allows overwriting stack metadata, including the saved registers (`EBX` and `EBP`) and the return address (`EIP`) of `check_password()`.

## Impact
- Allows overwriting the return address of the function `check_password()` to bypass security checks.

## NOTE
- The flag obtained during exploitation was:
```
SSof{Jump_to_wherever_you_want}
```

## Steps to reproduce
1. Connect to the URL: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25155`

2. By analyzing the program's source code and assembly, we observe that the `main` function reads user input into the variable `pass` using the `read()` function, which enforces a size limit (63 bytes), preventing a direct overflow of `pass`. However, the `check_password()` function then copies `pass` into a local `buffer` (allocated at `ebp-0x28`) using `strcpy()`, which performs no length validation, introducing a buffer overflow vulnerability.

- Inside `check_password()`, the stack layout is as follows: (buffer [top of the stack] -> saved EBX -> saved EBP -> saved EIP), meaning that `buffer` is placed at higher memory addresses than the saved registers. In that way, overflowing `buffer` allows overwriting the saved EBX, saved EBP, and the saved return address (`EIP`) due to their proximity on the stack.

- A naive overwrite of the return address causes program instability because `check_password()` saves the `EBX` register on the stack (at `ebp-0x4`), which the calling function expects to remain unchanged, so it needs to restore `EBX` from the stack before returning, otherwise this value is corrupted, and the program will crash.

- Therefore, the exploit must overwrite the `buffer`, then restore the original `EBX` and `EBP` values from `check_password()`'s stack frame, and finally overwrite the saved return address (`EIP`) with a controlled value to redirect execution.


3. Using gdb:
    1. Run `gdb check` (with the executable name).

    2. Disassemble the `main` and `check_password` functions to understand the stack layout:
    ```
    disassemble main
    disassemble check_password
    ```
    From the `main` disassembly, identify the target instruction to redirect execution to:
    ``` 
    0x080487d9 <+90>:    call   0x804869c <getflag>
    ```
    From `check_password`, note that `buffer` is at `ebp-0x28` and saved `EBX` is at `ebp-0x4`.
    
    3. Set breakpoints at the call to `check_password` and inside the function:
    ```
    b *main+78
    b *check_password+28
    run
    ```

    4. When the first breakpoint is hit (before calling `check_password`), continue to reach the second breakpoint (after `strcpy` in `check_password`):
    ```
    continue
    ```

    5. Inspect the stack frame of `check_password` to retrieve the saved register values:
    ```
    info f
    context
    ```
    Note the addresses where `ebx` and `ebp` are saved in `check_password`'s frame (`ebx at 0x804a000, ebp at 0xffffceb8`, so we can choose a value inside the register).

    6. From the assembly, the offset from `buffer` to saved `EBX` is `0x28 - 0x4 = 0x24` (36 bytes). The payload structure is:
    - 36 bytes to fill buffer and reach saved EBX
    - 4 bytes for saved EBX value
    - 4 bytes for saved EBP value
    - 4 bytes for return address (EIP)

    8. Retrieve the actual values of saved `EBX` and `EBP` from `check_password`'s stack frame and construct the payload to overwrite the return address with `0x080487d9` (the instruction that calls `getflag`).

    The final payload structure:
    ```python
    b'A'*0x24 + p32(saved_ebx) + p32(saved_ebp) + p32(0x080487d9)
    ```


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/super_secure_system.py)