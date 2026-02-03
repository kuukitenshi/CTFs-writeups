# Challenge `Write Specific Byte` Writeup

## Vulnerability
- The program is vulnerable to a **string format** attack because user-controlled input is passed directly to the `printf` function without a fixed format string.

## Where
- The vulnerability is located in the following function call inside the `vuln()` function, once the `buffer` variable contains user input and is used directly as the format string, allowing an attacker to control format specifiers.
```c
printf(buffer);
```

## Impact
- Exploitation of this vulnerability allows an attacker to overwrite a specific byte in memory using the `%hhn` format specifier, being the most significant byte (MSB) of the `target` variable overwritten with a precise value, bypassing the security check and allowing access to the flag.

## NOTE
- The binary is 32-bit.
- The exploit relies on single-byte memory writes.
- The `%hhn` format specifier is used to write only the least significant byte (8 bits) of the printed character count. In other hand, `%n` writes 4 bytes, and `%hn` writes 2 bytes.
- The flag obtained during exploitation was:
```
SSof{and_write_big_numbers}
```

## Steps to reproduce
1. Run the vulnerable binary locally, that will wait for user input, which is later passed directly to `printf`.
```
./05_write_specific_byte
```

2. Connect to: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25195`

3. By analyzing the source code, it is clear that user input is passed directly to `printf` without specifying a format string, enabeling an attacker to inject format specifiers such as `%x` and `%hhn`.

4. Using binary analysis tools such as `pwntools`, the address of the target variable can be obtained, and since the program checks the most significant byte of target, the target address is adjusted accordingly adding 3 bytes as an `unsigned int` occups 4 bytes.


5. To craft the payload, the address of the most significant byte of `target` is placed at the beginning of the input so that it is interpreted as an argument by `printf`.

The payload then prints 254 characters using `%254x`, that when combined with the 4 bytes already printed by the address itself, this results in a total of 258 characters printed (254 + 4 = 258). Since `%hhn` writes only the least significant byte of this value, the value written is 258 % 256 = 2. 
So the desired value is 254 because:
```
padding = (desired_value - bytes_already_printed) mod 256
padding = (2 - 4) mod 256 = 254
```

Finally, the `%7$hhn` format specifier writes this single-byte (1 byte) value to the MSB of target, satisfying the program's condition.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/write_specific_byte.py)