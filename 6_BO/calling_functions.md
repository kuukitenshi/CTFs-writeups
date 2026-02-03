# Challenge `Calling Functions` Writeup

## Vulnerability
- The program is vulnerable to a **Buffer Overflow** as it uses the unsafe `gets()` function, which does not perform bounds checking on user input, allowing the user to input more data than the allocated by the buffer (32 bytes), leading to an overwrite of the memory that is adjacent, changing the program's behaviour.

## Where
- The vulnerability is located in the `main` function, more specifically, on the variables allocated in the stack:
  - `buffer`: an array of chars used to store user input from `gets()`.
  - `fp`: a function pointer initialized to `0`.

## Impact
- Allows overwriting the function pointer `fp` to execute arbitrary functions, and consequently changing the program's behaviour.

## NOTE
- The flag obtained during exploitation was:
```
SSof{Buffer_Overflow_can_also_change_function_pointers}
```

## Steps to reproduce
1. Connect to the URL: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25153`

2. By analyzing the program’s source code, we observe that the local (stack) variables are allocated in the following order (save EIP -> save EBP -> fp -> buffer [top of the stack]) meaning that `buffer` is placed at a higher memory address than `fp`, in that way, overflowing `buffer` allows overwriting the `fp` variable due to their proximity on the stack.

3. Knowing this, it is only necessary to send an input string that fills the entire `buffer` (32 bytes) and then exceeds it with additional data, so that the total input length is greater than 32 bytes, overwriting the `fp` variable with the desired value.

4. As each char corresponds to 1 byte, sending more than 32 characters plus the string containing the address of the `win` function, as input is sufficient to overwrite the `fp` variable and change its value to the address of the other function.

5. Using gdb:
    1. Calculate the offset between the start of the `buffer` and the `fp`, as any crafted input exceding this distance will fill the buffer overwritting the value.

    2. Run `gdb functions` (with the exec name).
        
    3. Disassemble the `main` function to inspect the assembly and identify the instruction immediately before the `gets()` call:
    ```
    disassemble main
    ```
    From the disassembly, we can see that the `gets()` call occurs at offset `+71` from the start of `main`.

    4. Set a breakpoint at the instruction immediately before `gets()` and run the program:
    ```
    b *main+71
    run
    ```
        
    5. Once the breakpoint is hit, inspect the memory addresses of both variables:
    ```
    p &buffer
    p &fp
    ```
    The offset is calculated as:
    ```
    &fp - &buffer = 0xffffceac - 0xffffce8c = 0x20
    ```

    6. Get the address of the function `win`, that is `0x80486f1`:
    ```
    p win
    ```
    Note that the value needs to be sended backwards due to the little-endian layout.

    7. Provide an input that fills the offset to overwrite `fp` and call the other function, sending `0x20` bytes plus the address (`b"a"*0x20 + b"\xf1\x86\x04\x08"`).


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/calling_functions.py)