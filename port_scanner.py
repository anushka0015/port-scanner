import socket
import threading
from datetime import datetime

target = input("Enter target IP or hostname: ")
print(f"Scanning {target}...\n")
results = []
lock = threading.Lock()

def get_service(port):
    try:
        return socket.getservbyport(port)
    except:
        return "Unknown"

def scan_port(port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(1)
    result = sock.connect_ex((target, port))
    if result == 0:
        service = get_service(port)
        output = f"Port {port} is OPEN  -->  Service: {service}"
        print(output)
        with lock:
            results.append(output)
    sock.close()

threads = []
for port in range(1, 1025):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()
for t in threads:
    t.join()
filename = f"scan_{target}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
with open(filename, "w") as f:
    f.write(f"Scan results for {target}\n")
    f.write(f"Date: {datetime.now()}\n\n")
    for line in results:
        f.write(line + "\n")
print(f"\nScan complete. Results saved to {filename}")