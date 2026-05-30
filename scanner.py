import socket
import sys
from datetime import datetime
import time
import threading
import argparse

def grab_banner(ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)
        sock.connect((ip, port))

        if port in [80, 8080, 443]:
            sock.send(b"HEAD / HTTP/1.1\r\n\r\n")

        banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
        sock.close()

        if banner:
            return banner
        else:
            return None

    except:
        return None

def scan_port(target, port, open_port, lock):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))

        if result == 0:
            banner = grab_banner(target, port)
            with lock:
                open_port.append((port, banner))
        sock.close()
    except:
        pass

def fast_scan(target, open_ports, lock):
    threads =[]
    ports = range(1, 1001)
    for port in ports:
        t = threading.Thread(target=scan_port, args=(target, port, open_ports, lock))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

def common_scan(target, open_ports, lock):
    ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 443, 445, 3389, 5985, 8080]
    for port in ports:
        scan_port(target, port, open_ports, lock)

def stealth_scan(target, open_ports, lock):
    ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 443, 445, 3389, 5985, 8080]
    for port in ports:
        scan_port(target, port, open_ports, lock)
        time.sleep(1.5)


def main():
    parser = argparse.ArgumentParser(description="dhboss Port Scanner")
    parser.add_argument("-t", "--target", required=True, help="Target IP Address")
    parser.add_argument("-m", "--mode", required=True, choices=["fast", "common", "stealth"], help="Scan mode")

    args = parser.parse_args()

    open_ports = []
    lock = threading.Lock()

    print("=" * 40)
    print(" dhboss Port Scanner")
    print(" Target: " + args.target)
    print(" Mode: " + args.mode)
    print(" Started: " + str(datetime.now()))
    print("=" * 40)

    services = {21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
                80: "HTTP", 110: "POP3", 135: "RPC", 139: "NetBIOS",
                443: "HTTPS", 445: "SMB", 3389: "RDP", 5985: "WinRM", 8080: "HTTP-Alt"}

    # call the right scan based on args.mode
    if args.mode == "fast":
        fast_scan(args.target, open_ports, lock)
    elif args.mode == "common":
        common_scan(args.target, open_ports, lock)
    else:
        stealth_scan(args.target, open_ports, lock)

    print("\n" + "=" * 40)
    print ("Scan Complete")
    print("Open Ports Found: " + str(len(open_ports)))
    print("=" * 40)

    with open(args.target + "_portscan.txt", "w") as file:
        for port, banner in open_ports:
            service = services.get(port, "Unknown")
            print("[+] Port " + str(port) + " (" + service + ") - Banner: " + str(banner))
            file.write("Port " + str(port) + " (" + service + ") - Banner: " + str(banner) + "\n")

if __name__ == "__main__":
    main()