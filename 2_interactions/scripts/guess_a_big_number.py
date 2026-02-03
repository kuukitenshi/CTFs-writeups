import requests

SERVER = "http://mustard.stt.rnl.tecnico.ulisboa.pt"
PORT = 25052 
link = f"{SERVER}:{PORT}"

# session to persist the cookies between requests
s = requests.Session()

# set the user cookie
s.get(link)

low = 0
high = 10**50 # very big number

# binary search
while low <= high:
    mid = (low+high) // 2
    response = s.get(f"{link}/number/{mid}")
    content = response.text
    print(f"Guess: {mid} || Response: {content}")

    if "higher" in content.lower():
        low = mid + 1
    elif "lower" in content.lower():
        high = mid - 1
    elif "ssof" in content.lower():
        print("FLAG:", content)
        break
    else:
        print("Unexpected response:", content)
        break