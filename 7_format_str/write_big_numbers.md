# Challenge `Write Big Numbers` Writeup

## Vulnerability
- The program is vulnerable to a **string format** attack because user-controlled input is passed directly to the `printf` function without a fixed format string.

## Where
- The vulnerability is located in the following function call inside the `vuln()` function, once the `buffer` variable contains user input and is used directly as the format string, allowing an attacker to control format specifiers.
```c
printf(buffer);
```

## Impact
- Exploitation of this vulnerability allows an attacker to overwrite large values in memory, specifically the target variable, so the attacker can overwrite `target` with the value `0xdeadbee`, bypassing the program’s security check and gaining access to the flag.

## NOTE
- The binary is 32-bit.
- The exploit relies on half-word memory writes.
- The `%hn` format specifier is used to write 2 bytes (16 bits) at a time.
- The overwrite is performed in two steps (least significant half, then most significant half).
- The flag obtained during exploitation was:
```
SSof{and_write_Very_BIIIIIG_numbers}
```

## Steps to reproduce
1. Run the vulnerable binary locally, that will wait for user input, which is later passed directly to `printf`.
```
./06_write_big_number
```

2. Connect to: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25196`

3. By analyzing the source code, it is clear that user input is passed directly to `printf` without specifying a format string, enabeling an attacker to inject format specifiers such as `%x` and `%hn`.

4. Using binary analysis tools such as `pwntools`, the address of the `target` variable can be obtained.

5. Since the goal is to write the 32-bit value `0xdeadbeef`, the overwrite is split into two 16-bit half-word writes due to the limitation of the `%hn` format specifier, which can only write 2 bytes at a time. 

On a little-endian system, the least significant half corresponds to `0xbeef`, while the most significant half corresponds to `0xdead`. To perform this operation, the payload places two addresses at the beginning of the input: the address of `target` and the address of `target + 2`. As each address occupies 4 bytes, this results in 8 bytes already printed before any format specifiers are processed.

To write the least significant half (`0xbeef`, which is 48879 in decimal), the total number of printed characters must reach this value when the first `%hn` is executed. Since 8 characters have already been printed by the two addresses, the required padding is calculated as `48879 − 8 = 48871`, being produced using the format specifier `%48871x`, and the subsequent `%7$hn` writes the value `0xbeef` into the lower half of the `target` variable.

After the first write, the total number of printed characters is 48879. The next goal is to overwrite the most significant half with `0xdead`, which corresponds to 57005 in decimal. To reach this value, an additional padding of `57005 − 48879 = 8126` characters is required, achieved with `%8126x`. Finally, `%8$hn` writes the updated character count into `target + 2`, completing the overwrite. 

In general, this technique follows the formulas:
``` 
padding_1 = desired_low − bytes_already_printed
padding_2 = desired_high − desired_low
```

**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/write_big_numbers.py)