from pwn import *
import re

SERVER = "mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25055
link = f"{SERVER}:{PORT}"


def get_number(label, text):
    """ Extract an integer following a given label in the text"""
    match = re.search(rf"{label}\s*[:\s]+(-?\d+)", text)
    return int(match.group(1)) if match else None


def get_target(conn):
    """" Get the target number from the initial server response banner """
    data = conn.recvuntil(b"(type FINISH)?").decode()
    # content e.g: 'Welcome.\nThis game is simple. Ask for numbers until you get to 94'
    return get_number("to", data)


def get_more(conn):
    """ Send MORE and extract the provided number """
    conn.sendline(b"MORE")
    # content e.g: 'Here you have: 42'
    line = conn.recvline_contains(b"Here you have").decode()
    return get_number("have", line)


# run a remote process
conn = remote(SERVER, PORT, timeout=9999)

target = get_target(conn)
print("Target: ", target)
	
curr = 0
while curr != target:
    value = get_more(conn)
    curr += value
    if curr != target: # clean buffer before next request
        conn.recvuntil(b"(type FINISH)?")

conn.sendline(b"FINISH")
finish = conn.recvall()
print("FLAG:", finish.decode())

