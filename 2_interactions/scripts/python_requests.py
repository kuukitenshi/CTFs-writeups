import requests

SERVER = "http://mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25053
link = f"{SERVER}:{PORT}"

# session to persist the cookies between requests
s = requests.Session()

# set the user cookie
response = s.get(link)
content = response.text

# content e.g.: 'This game is simple. Ask for numbers until you get to your
# target 17.<br>Your current value is: 0<br>Call /more to ask for numbers<br>
# Call /finish once you are done'
target = int(content.split(".")[1].split(" ")[-1][0:])
curr = int(content.split("<br>")[1].split(" ")[-1])
print("Current:", curr)
print("Target:", target)

while(curr != target):
   more_resp = s.get(f"{link}/more")
   value = int(more_resp.text.split("<br>")[0].split(" ")[-1])
   curr += value
   print("Added:", value, "|| New Current:", curr)

fin = s.get(f"{link}/finish")
print("FLAG:", fin.text)
