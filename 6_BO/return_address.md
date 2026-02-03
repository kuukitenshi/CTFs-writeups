# Challenge `Returning Address` Writeup

## Vulnerability
- The program is vulnerable to a **Buffer Overflow** as it uses the unsafe `gets()` function, which does not perform bounds checking on user input, allowing the user to input more data than the allocated by the buffer (10 bytes), leading to an overwrite of the memory that is adjacent, changing the program's behaviour.

## Where
- The vulnerability is located in the `challenge` function, more specifically, in the local variable `buffer` that is an array of chars used to store user input from `gets()`, that through its overflow, allows the overwrite of the return address of `challenge()` that is stored in the stack (saved instruction pointer `EIP`).

## Impact
- Allows overwriting the return address of the function `challenge()` redirecting the program flow to the function `win()`.

## NOTE
- The flag obtained during exploitation was:
```
SSof{Overflow_of_saved_r37urn_address}
```

## Steps to reproduce
1. Connect to the URL: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25154`

2. By analyzing the program's source code and assembly, we observe that the local (stack) variable is allocated in the following order (save EIP -> save EBP -> buffer [top of the stack]), meaning that `buffer` is placed at a higher memory address than the saved `EIP`. In that way, overflowing `buffer` allows overwriting the saved EBP and then the saved return address (`EIP`) due to their proximity on the stack.

3. Knowing this, it is only necessary to send an input string that fills the entire `buffer` (10 bytes) and then exceeds it with additional data, so that the total input length is greater than 10 bytes, overwriting the return address of `challenge()` with the desired value.

4. As each char corresponds to 1 byte, sending more than 10 characters plus the string containing the address of the `win` function, as input is sufficient to overwrite the `eip` and change its value to the address of the other function.

5. Using gdb:
    1. Calculate the offset between the start of the `buffer` and the `EIP`, as any crafted input exceding this distance will fill the buffer overwritting the value.

    2. Run `gdb return` (with the exec name).
        
    3. Disassemble the `challenge` function to inspect the assembly and identify the instruction immediately before the `gets()` call:
    ```
    disassemble challenge
    ```
    From the disassembly, we can see that the `gets()` call occurs at offset `+48` from the start of `challenge`.

    4. Set a breakpoint at the instruction immediately before `gets()` and run the program:
    ```
    b *challenge+48
    run
    ```
    
    5. Use the `info f` command to find the return address `eip`, getting `eip at 0xffffceac`.
    
    6. Inspect the memory addresses of the `buffer` variable:
    ```
    p &buffer
    ```
    The offset is calculated as:
    ```
    &eip - &buffer = 0xffffceac - 0xffffce96 = 0x16
    ```

    6. Get the address of the function `win`, that is `0x80486f1`:
    ```
    p win
    ```
    Note that the value needs to be sended backwards due to the little-endian layout.

    7. Provide an input that fills the offset to overwrite `fp` and call the other function, sending `0x16` bytes plus the address (`b"a"*0x16 + b"\xf1\x86\x04\x08"`).


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/return_address.py)