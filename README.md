\# Simple Network Port Scanner



A lightweight TCP port scanner built in Python for educational purposes and authorized network auditing.



\## Features



\- Scan individual hosts for open TCP ports

\- Customisable port ranges

\- Identifies common services by the specific port numbers (!)

\- Clean CLI output with scan timestamps - viable overtime



\## Usage



```bash

\# Scan common ports (1-1024) on a target

python portscanner.py 192.168.1.1



\# Scan a specific range

python portscanner.py 192.168.1.1 -s 20 -e 100



\# Scan a single port

python portscanner.py 192.168.1.1 -s 80 -e 80

