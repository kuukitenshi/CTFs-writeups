# Challenge `Super Secure Lottery` Writeup

## Vulnerability
- The program is vulnerable to a **Buffer Overflow** caused by an incorrect size used in a `read()` call.
- The `read()` function accepts more bytes than the destination buffer can hold, allowing data to overflow into adjacent stack variables.

## Where
- The vulnerability occurs in the `run_lottery()` function, more specifically in the local variable in the stack, during the `read()`, because reads `GUESS_SIZE` bytes into `guess` array, even though `GUESS_SIZE > LOTTERY_LEN`.

## Impact
- Allows overwriting the `lottery` variable with attacker-controlled data, forcing `guess == prize`, and satisfying the program’s win condition.

## NOTE
- The flag obtained during exploitation was:
```
SSof{You_will_NeVeR_guess_a_totally_random_lottery}
```

## Steps to reproduce
1. Connect to the URL: `nc mustard.stt.rnl.tecnico.ulisboa.pt:25161`

2. By analyzing the program's source code and assembly, we observe that the program generates a random string and stores it in `lottery`, then reads user input into the `guess` buffer, and if `guess` matches `prize`, the user wins.

- However `read()` function reads `GUESS_SIZE` bytes into `guess`, but `guess` is only allocated with `LOTTERY_LEN` bytes. So, this mismatch allows overflowing `guess` and overwriting the adjacent `prize` variable.

- Although stack canaries are enabled, they are only checked when a function returns, but the `run_lottery()` does not return before comparing `guess` and `prize`. Therefore, the overflow occurs without triggering stack canary detection.

3. Using gdb:
    1. Run `gdb lottery` (with the executable name).

    2. Compute the offset between the `guess` variable and the `prize` (`lottery`) variable, which is 48 bytes. Knowing that `guess` is 8 bytes, and taking into account the data on the stack between these variables, namely the stack canary (4 bytes) and other local variables and padding (12 bytes), the total number of bytes required to overflow the buffer is 40 bytes.
    
    4. Provide an input longer than `LOTTERY_LEN` (8 bytes) that fills the `guess` buffer, overwrites the padding between `guess` and `prize` (40 random bytes), and finally overwrites the `prize` variable with the same value as `guess`.


**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/super_secure_lottery.py)



