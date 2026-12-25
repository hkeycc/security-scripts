import sys
if len(sys.argv) <2:
 sys.exit("usage: python3 parse.py <logfile>\nScript terminating...")
filename = sys.argv[1]


with open(filename) as f:
 counts ={}
 for line in f:
      if "Failed password" in line:
        parts = line.strip().split()
        ip = parts[-3]
        counts[ip] = counts.get(ip,0) +1
 for ip, n in sorted(counts.items(), key =lambda pair: pair[1], reverse=True):
  print(f"{ip} {n}")
