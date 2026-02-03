# Challenge `Calling Functions Again` Writeup

## Vulnerability
- The program is vulnerable to a **string format** attack because user-controlled input is passed directly to the `printf` function without a fixed format string.

## Where
- The vulnerability is located in the following function call inside the `vuln()` function, once the `buffer` variable contains user input and is used directly as the format string, allowing an attacker to control format specifiers.
```c
printf(buffer);
```

## Impact
- Exploiting this vulnerability allows an attacker to overwrite entries in the Global Offset Table (GOT). 
- By overwriting the entry of the `puts` function with the address of the `win` function, when `puts` is later called by the program, the execution is redirected to `win()`, printing sensitive data, as the flag.
- Allows redirecting execution to an arbitrary function.

## NOTE
- The binary is 32-bit.
- The exploit relies on half-word memory writes.
- The `%hn` format specifier is used to write 2 bytes (16 bits) at a time.
- The overwrite is performed in two steps (least significant half, then most significant half).
- The flag obtained during exploitation was:
```
SSof{you_GOT_me}
```

## Steps to reproduce
1. Run the vulnerable binary locally, that will wait for user input, which is later passed directly to `printf`.
```
./07_call_functions
```

2. Connect to: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25197`

3. By analyzing the source code, program calls `printf(buffer)` without specifying a format string, allowing an attacker to inject format specifiers such as `%x` and `%hn`.

4. Using binary analysis tools such as `pwntools`, the address of the `win` function and the GOT entry for `puts` can be obtained.

5. Since the objective is to overwrite the Global Offset Table (GOT) entry of the `puts` function with the address of the `win` function, the 32-bit address of `win` must be written into memory. Due to the limitation of the `%hn` format specifier, which can only write 16 bits (2 bytes) at a time, this overwrite is split into two separate half-word writes.

Because the system is little-endian, memory is written starting from the least significant bytes. For this reason, the least significant half of the `win` address is written first, followed by the most significant half.

To achieve this, the payload places two addresses at the beginning of the input: the address of `puts@GOT`, which targets the lower half of the entry, and the address of `puts@GOT + 2`, which targets the upper half. Since each address occupies 4 bytes, this results in 8 bytes already printed before any format specifiers are processed by `printf`.

The first padding is computed dynamically so that, when the first `%7$hn` is executed, the total number of characters printed by `printf` matches the decimal value of the least significant 16 bits of the `win` function address. Since the payload begins by printing two addresses (`puts@GOT` and `puts@GOT + 2`), a total of 8 bytes before the format string is processed, this value is subtracted from the desired lower half of the `win` address, and the result is taken modulo `0x10000` to respect the 16‑bit wrap‑around semantics of `%hn`. The `%7$hn` specifier then writes this value into the lower 16 bits of the `puts` GOT entry.

After the first write, the total number of printed characters equals the lower half of the `win` address. To write the upper 16 bits, the payload increases the printed character count by the difference between the most significant and least significant halves of the `win` address, again using a modulo `0x10000` adjustment. When `%8$hn` is executed, it writes this updated character count into `puts@GOT + 2`, completing the overwrite. As a result, the GOT entry for `puts` now points to the `win` function, and execution is redirected when `puts` is called.

In general, this technique follows the formulas:
``` 
padding_1 = desired_low − bytes_already_printed
padding_2 = desired_high − desired_low
```

6. Once the GOT entry of `puts` is overwritten, any subsequent call to `puts` will instead execute `win()`, causing the program to print the flag, hijackeing the control flow.

**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/calling_functions_again.py)