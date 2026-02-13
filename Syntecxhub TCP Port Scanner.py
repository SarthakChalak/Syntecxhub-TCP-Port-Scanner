import socket
import threading
from datetime import datetime

print("=" * 50)
print("        Simple TCP Port Scanner")
print("=" * 50)

target = input("Enter target host (IP or domain): ")
start_port = int(input("Enter starting port: "))
end_port = int(input("Enter ending port: "))

try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid host name.")
    exit()

print(f"\nScanning Target: {target_ip}")
print(f"Time Started: {datetime.now()}")
print("-" * 50)

log_file = open("scan_results.txt", "w")
log_file.write(f"Scan results for {target_ip}\n")
log_file.write(f"Started at: {datetime.now()}\n\n")

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            print(f"[OPEN] Port {port}")
            log_file.write(f"[OPEN] Port {port}\n")
        else:
            print(f"[CLOSED] Port {port}")
        
        s.close()

    except Exception as e:
        print(f"Error scanning port {port}: {e}")

threads = []

for port in range(start_port, end_port + 1):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

log_file.write("\nScan Completed.\n")
log_file.close()

print("\nScan Completed.")
print("Results saved in scan_results.txt")