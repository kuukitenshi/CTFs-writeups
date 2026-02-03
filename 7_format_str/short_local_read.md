# Challenge `Short Local Read` Writeup

## Vulnerability
- The program is vulnerable to a **string format** attack because user-controlled input is passed directly to the `printf` function without a fixed format string.

## Where
- The vulnerability is located in the following function call inside the `vuln()` function, once the `buffer` variable contains user input and is used directly as the format string, allowing an attacker to control format specifiers.
```c
printf(buffer);
```

## Impact
- Exploiting this vulnerability allows an attacker to read arbitrary values from the stack, leak sensitive memory contents, inspect function arguments and stack layout, and extract secret data stored in memory.

## NOTE
- The binary is 32-bit.
- The exploit relies only on reading stack memory, not writing.
- The flag obtained during exploitation was:
```
SSof{Positional_arguments_ftw}
```

## Steps to reproduce
1. Run the vulnerable binary locally, that will wait for user input, which is later passed directly to `printf`.
```
./02_local_short_read
```

2. Connect to: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25192`

3. By analyzing the source code, it is clear that user input is passed directly to `printf` without specifying a format string, enabeling an attacker to inject format specifiers and access stack memory.

4. Through binary analysis and testing, it is determined that the sensitive variable (secret_value) is located at the 7th stack position at the time of the `printf` call.

And as the input length is restricted to 5 bytes, the payload must be short. So, format specifier `%7$s` satisfies this constraint and directly targets the correct stack position, causing the `printf` to interpret the value at the 7th stack position as a pointer to a string and print its contents.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/short_local_read.py)