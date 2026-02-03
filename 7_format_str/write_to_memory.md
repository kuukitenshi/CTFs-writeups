# Challenge `Write to Memory` Writeup

## Vulnerability
- The program is vulnerable to a **string format** attack because user-controlled input is passed directly to the `printf` function without a fixed format string.

## Where
- The vulnerability is located in the following function call inside the `vuln()` function, once the `buffer` variable contains user input and is used directly as the format string, allowing an attacker to control format specifiers.
```c
printf(buffer);
```

## Impact
- Exploitation of this vulnerability allows an attacker to write arbitrary values to memory using the `%n` format specifier, such as overwriting the `target` variable, which controls access to the flag, setting it to any non-zero value, bypassing the security check.

## NOTE
- The binary is 32-bit.
- The exploit relies on writing to memory, not just reading.
- The `%n` format specifier is used to perform the write.
- The flag obtained during exploitation was:
```
SSof{You_can_write_wherever_you_want}
```

## Steps to reproduce
1. Run the vulnerable binary locally, that will wait for user input, which is later passed directly to `printf`.
```
./03_write
```

2. Connect to: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25193`

3. By analyzing the source code, it is clear that user input is passed directly to `printf` without specifying a format string, enabeling an attacker to inject format specifiers such as `%x` and `%n`.

4. Using binary analysis tools such as `pwntools`, the address of the `target` variable can be obtained.

5. To craft the malicious payload, the address of the `target` variable is placed at the beginning of the input so that it is interpreted as an argument by `printf`, allowing the `%n` format specifier to use that address as its write destination. 

The payload then includes a sequence of `%08x` specifiers to advance `printf`’s internal argument pointer until it reaches the position of the target address on the stack. 

Finally, the `%n` specifier is used to write the total number of characters printed so far into the memory location pointed to by target. Since this value is non-zero, the security check is bypassed, allowing the program to reveal the flag.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/write_to_memory.py)