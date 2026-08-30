import socket
import argparse
import sys
from concurrent.futures import ThreadPoolExecutor



parser = argparse.ArgumentParser(description="simple port scanner")
parser.add_argument("target", metavar="<target-ip>", help="target IP-Address")
parser.add_argument("--ports", default="1-1000", metavar="<start-end>", help="port range, e.g. 20-100")
args = parser.parse_args()

target = args.target
port_range = args.ports

try:
    parts = port_range.split("-")
    start = int(parts[0])
    end = int(parts[1])
except IndexError:
    print(f"invalid port format: '{port_range}' - expected range input e.g. 20-100")
    sys.exit(1)
except ValueError:
    print(f"invalid port input - expected numbers as input e.g. 20-100")
    sys.exit(1)
    
try:
     socket.gethostbyname(target)
except socket.gaierror:
    print(f"The given IP-Address '{target}' is not valid - please enter a valid IP-Address")
    sys.exit(1)
    
service_map = { 21: "FTP",
                22: "SSH",
                80: "HTTP",
                443: "HTTPS",
                3389: "RDP"
                }
    
ports = range(start, end + 1)

def port_scanner(ports, target):
    with ThreadPoolExecutor(max_workers=100) as executor:
        for port in ports:
            executor.submit(scan_one_port, target, port)
    
    
def scan_one_port(target, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex((target, port))
        
    if result == 0:
        print(f"Port {port} is open -> {service_map.get(port, 'unknown service')}") 
    sock.close()
    

try:
    port_scanner(ports, target)
except KeyboardInterrupt:
    print(" The scanner has been interrupted successfully.")
    sys.exit(1)