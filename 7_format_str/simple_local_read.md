# Challenge `Simple Local Read` Writeup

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
SSof{There_are_no_secrets_in_stack}
```

## Steps to reproduce
1. Run the vulnerable binary locally, that will wait for user input, which is later passed directly to `printf`.
```
./01_local_read
```

2. Connect to: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25191`

3. By analyzing the source code, it is clear that user input is passed directly to `printf` without specifying a format string. This enables an attacker to inject format specifiers such as `%x` and `%s`.

4. To locate sensitive data on the stack, the following payload is sent:
``` 
%08x.%08x.%08x.%08x.%08x.%08x.%s
``` 
Reads the first six stack values using `%08x`, enumerating stack values, and interprets the 7th stack argument as a string using `%s`, which causes `printf` to treat the value at that position as a pointer to a string and print its contents.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/simple_local_read.py)