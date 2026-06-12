#!/usr/bin/env python3
"""
Simple Network Port Scanner
A lightweight TCP port scanner for educational and authorized use only.
"""

import socket
import sys
import argparse
from datetime import datetime


def scan_port(target, port):
    """Scan a single port. Returns True if open, False if closed/filtered."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.0)
        result = sock.connect_ex((target, port))
        sock.close()
        return result == 0
    except socket.gaierror:
        print(f"[!] Could not resolve hostname: {target}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user.")
        sys.exit(0)


def scan_range(target, start_port, end_port):
    """Scan a range of ports and return results."""
    print(f"\n[*] Starting scan on {target}")
    print(f"[*] Time started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"[*] Scanning ports {start_port}-{end_port}...\n")
    
    open_ports = []
    
    for port in range(start_port, end_port + 1):
        print(f"  Scanning port {port}...", end="\r")
        if scan_port(target, port):
            try:
                service = socket.getservbyport(port)
            except OSError:
                service = "unknown"
            open_ports.append((port, service))
            print(f"  [OPEN] Port {port} ({service})")
    
    print("\n" + "=" * 50)
    print(f"[*] Scan complete. Time: {datetime.now().strftime('%H:%M:%S')}")
    print(f"[*] Open ports found: {len(open_ports)}")
    
    if open_ports:
        print("\n[+] Open Ports:")
        for port, service in open_ports:
            print(f"    {port}/tcp  -  {service}")
    else:
        print("\n[-] No open ports found in range.")
    
    return open_ports


def main():
    parser = argparse.ArgumentParser(
        description="Simple TCP Port Scanner - For authorized use only"
    )
    parser.add_argument("target", help="Target IP address or hostname")
    parser.add_argument(
        "-s", "--start", type=int, default=1,
        help="Start port (default: 1)"
    )
    parser.add_argument(
        "-e", "--end", type=int, default=1024,
        help="End port (default: 1024)"
    )
    
    args = parser.parse_args()
    
    print("=" * 50)
    print("  SIMPLE NETWORK PORT SCANNER")
    print("  For educational & authorized use only")
    print("=" * 50)
    
    scan_range(args.target, args.start, args.end)


if __name__ == "__main__":
    main()