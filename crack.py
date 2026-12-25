import hashlib
import sys

if len(sys.argv) < 3:
 sys.exit("usage: python3 crack.py <target_hash> passwords.txt")

target = sys.argv[1]
password_file = sys.argv[2]
with open(password_file) as f:
 for line in f:
  guess = line.strip()
  ghash = hashlib.sha256(guess.encode()).hexdigest()

  if ghash == target:
   print(f"Matching password found: {guess}")
