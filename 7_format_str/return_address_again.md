# Challenge `Return Address Again` Writeup

## Vulnerability
- The program is vulnerable to a **string format** attack because user-controlled input is passed directly to the `printf` function without a fixed format string.

## Where
- The vulnerability is located in the following function call inside the `vuln()` function, once the `buffer` variable contains user input and is used directly as the format string, allowing an attacker to control format specifiers.
```c
printf(buffer);
```

## Impact
- Exploiting this vulnerability allows an attacker to overwrite the return address of the `vuln` function, redirecting the execution flow to the `win` (arbitrary) function.

## NOTE
- The binary is 32-bit.
- The exploit relies on half-word memory writes.
- The `%hn` format specifier is used to write 2 bytes (16 bits) at a time.
- The overwrite is performed in two steps (least significant half, then most significant half).
- The flag obtained during exploitation was:
```
SSof{returning_to_the_same_old_things}
```

## Steps to reproduce
1. Run the vulnerable binary locally, that will wait for user input, which is later passed directly to `printf`.
```
./08_return
```

2. By inspecting the source code, it becomes clear that the program calls `printf(buffer)` without specifying a format string. This allows an attacker to inject format specifiers such as `%x` and `%hn`, enabling both information disclosure (stack leaks) and arbitrary memory writes.

3. In the first execution of the program, the goal is only to leak information, not to perform the overwrite yet. By connecting to `nc mustard.stt.rnl.tecnico.ulisboa.pt:25198` and sending a payload such as `%08x`, the program prints the first value from the stack at the moment of the `printf` call. This leaked value corresponds to a stack address.

This step must be done in a  separate session, because the leaked address is only needed to calculate where the return address is located, and the program terminates after handling the input.

4. By inspecting the stack frame with `gdb`, it is possible to identify where the saved return address is stored. Running the command `info frame` reveals that the saved return address (`EIP`) is located at address `0xffffce8c`.

Analysis of the stack frame shows that 0x90 bytes (144 bytes) are reserved for local variables in the `vuln` function. As a result, the saved return address is positioned 144 bytes above the first stack value leaked during the `printf` call.

Therefore, by adding 144 bytes to the leaked stack address, the exact memory location of the saved return address is obtained, and this address can then be targeted by the format string exploit to overwrite the return address and redirect execution flow.

5. Using binary analysis tools such as `pwntools`, we can retrieve the address of the `win` function from the binary.

6. A new connection to the service is required to perform the overwrite.  
This second session uses the previously calculated return address and crafts a payload to overwrite it with the address of `win`.

7. As the objective is to overwrite the return address of the `vuln` function with the address of `win`, and since the `%hn` format specifier can only write 16 bits (2 bytes) at a time, the 32-bit `win` address is split into two 16-bit half-words. On a little-endian system, the least significant half of the address is written first, followed by the most significant half.

The payload places two addresses at the beginning of the input: the return address (to overwrite the lower 16 bits), and the return address + 2 (to overwrite the upper 16 bits). As each address occupies 4 bytes, this results in 8 bytes already printed before the format string is processed.

8. The first padding is calculated so that, when `%7$hn` is executed, the total number of printed characters equals the decimal value of the least significant 16 bits of the `win` address. Since 8 bytes have already been printed, this value is subtracted and the result is taken modulo `0x10000` to respect the 16-bit wrap-around semantics of `%hn`.

The second padding increases the printed character count so that it matches the most significant 16 bits of the `win` address, again using a modulo `0x10000` adjustment.

In general, this technique follows the formulas:
``` 
padding_1 = desired_low − bytes_already_printed
padding_2 = desired_high − desired_low
```

9. When `%7$hn` and `%8$hn` are executed, the return address of the `vuln` function is fully overwritten with the address of `win`.

The specifiers `%7$hn` and `%8$hn` refer to the 7th and 8th arguments read by `printf` from the stack. The payload is crafted so that these arguments correspond to the addresses of the lower and upper 16 bits of the saved return address. 

10. When the `vuln` function returns, execution flow is redirected to `win()`, causing the program to print the flag and successfully hijacking control flow.

**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/return_address_again.py)