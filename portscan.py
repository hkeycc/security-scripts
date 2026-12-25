import socket
import sys

if len(sys.argv) < 2:
 sys.exit("usage: python3 portscan.py <host>")


domain = sys.argv[1]

for port in range (20,100):
        s =socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        result =s.connect_ex((domain, port))
        if result==0:
                print(f"port {port} open")
        s.close()




