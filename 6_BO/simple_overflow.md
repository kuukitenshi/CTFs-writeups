# Challenge `Simple Overflow` Writeup

## Vulnerability
- The program is vulnerable to a **Buffer Overflow** as it uses the unsafe `gets()` function, which does not perform bounds checking on user input, allowing the user to input more data than the allocated by the buffer (128 bytes), leading to an overwrite of the memory that is adjacent, changing the program's behaviour.

## Where
- The vulnerability is located in the `main` function, more specifically, on the variables allocated in the stack:
  - `buffer`: an array of chars used to store user input from `gets()`.
  - `test`: an integer initialized to `0`.

## Impact
- Allows bypassing the `if` condition by overwriting the `test` variable, and consequently changing the program's behaviour.

## NOTE
- The flag obtained during exploitation was:
```
SSof{Buffer_Overflow_to_control_local_variables}
```

## Steps to reproduce
1. Connect to the URL: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25151`

2. By analyzing the program’s source code, we observe that the local (stack) variables are allocated in the following order (save EIP -> save EBP -> test -> buffer [top of the stack]) meaning that `buffer` is placed at a higher memory address than `test`, in that way, overflowing `buffer` allows overwriting the `test` variable due to their proximity on the stack.

3. Knowing that, is only needed to send a string bigger than the `buffer` size of 128, as an input.

4. As each char corresponds to 1 byte, sending more than 128 characters as input is sufficient to overwrite the `test` variable and change its value to a non-zero value.

5. Alternative solutions:
    - Manually input a long string (more than 128 characters) directly in the terminal to trigger the overflow.

    OR

    - Using gdb:
        1. Calculate the offset between the start of the `buffer` and the `test`, as any crafted input exceding this distance will fill the buffer overwritting test.

        2. Run `gdb simple` (with the exec name).
        
        3. Disassemble the `main` function to inspect the assembly and identify the instruction immediately before the `gets()` call:
        ```bash
        disassemble main
        ```
        From the disassembly, we can see that the `gets()` call occurs at offset `+71` from the start of `main`.

        4. Set a breakpoint at the instruction immediately before `gets()` and run the program:
        ```bash
        b *main+71
        run
        ```
        
        5. Once the breakpoint is hit, inspect the memory addresses of both variables:
        ```bash
        p &buffer
        p &test
        ```
        The offset is calculated as:
        ```
        &test - &buffer = 0xffffceac - 0xffffce2c = 0x80
        ```

        6. Provide an input longer than this offset to overwrite `test` and bypass the conditional check, for example, sending `0x81` bytes (`"a"*0x81`).


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/simple_overflow.py)