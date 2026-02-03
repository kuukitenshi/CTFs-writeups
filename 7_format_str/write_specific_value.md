# Challenge `Write Specific Value` Writeup

## Vulnerability
- The program is vulnerable to a **string format** attack because user-controlled input is passed directly to the `printf` function without a fixed format string.

## Where
- The vulnerability is located in the following function call inside the `vuln()` function, once the `buffer` variable contains user input and is used directly as the format string, allowing an attacker to control format specifiers.
```c
printf(buffer);
```

## Impact
- Exploitation of this vulnerability allows an attacker to write arbitrary values to memory using the `%n` format specifier, such as overwriting the `target` variable, which controls access to the flag, setting it to a specific value (327), bypassing the security check.

## NOTE
- The binary is 32-bit.
- The exploit relies on writing to memory, not just reading.
- The `%n` format specifier is used to perform the write.
- The flag obtained during exploitation was:
```
SSof{And_you_can_write_whatever_you_want}
```

## Steps to reproduce
1. Run the vulnerable binary locally, that will wait for user input, which is later passed directly to `printf`.
```
./04_match_value
```

2. Connect to: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25194`

3. By analyzing the source code, it is clear that user input is passed directly to `printf` without specifying a format string, enabeling an attacker to inject format specifiers such as `%x` and `%n`.

4. Using binary analysis tools such as `pwntools`, the address of the `target` variable can be obtained.

5. To craft the malicious payload, the address of the `target` variable is placed at the beginning of the input so that it is interpreted as an argument by `printf`.

The payload then includes a sequence of `%323x`, that when combined with the 4 bytes already printed on the `target_address` (32 bits = 4 bytes), so, the total number of printed characters equals 327 (323 + 4 = 327).

Finally, the `%7$n` specifier is used to write the total number of characters printed so far into the memory location pointed to by `target`, being set to the exact value required to bypass the check and reveal the flag.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/write_specific_value.py)