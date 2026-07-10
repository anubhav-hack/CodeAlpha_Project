# NetScan - Python Network Scanner

A lightweight multithreaded Python-based network scanner that discovers active devices on a local network using ICMP (Ping) requests.

---

## Project Description

NetScan is a command-line network scanning tool developed in Python. It automatically detects the local network or scans a user-specified network and identifies all active hosts by sending ICMP ping requests.

This project demonstrates the use of:

- Python Networking
- IP Addressing
- Multithreading
- Command-Line Interface (CLI)
- Subprocess Management

---

##  Features

-  Automatically detects the local network
-  Scan a custom IP network
-  Fast multithreaded scanning (100 threads)
- Cross-platform support (Linux & Windows)
-  User-friendly command-line interface
-  Displays active hosts only
-  Graceful error handling

---

##  Technologies Used

- Python 3
- socket
- ipaddress
- subprocess
- concurrent.futures
- platform
- regular expressions (re)

> No external Python libraries are required.

---

##  Project Structure

```
CodeAlpha_Project/
│
├── netscan.py
├── README.md
├── LICENSE
└── screenshots/
    ├── scan.png
    ├── help.png
    └── custom_scan.png
```

---

##  Installation

Clone the repository:

```bash
git clone https://github.com/anubhav-hack/CodeAlpha_Project.git
```

Move into the project folder:

```bash
cd CodeAlpha_Project
```

Check Python installation:

```bash
python3 --version
```

Run the program:

```bash
python3 netscan.py
```

---

## 💻 Usage

### Scan the current network

```bash
python3 netscan.py
```

Example Output

```text
Scanning network: 10.0.2.0/24

Online hosts:
10.0.2.2
10.0.2.3
10.0.2.15
```

---

### Scan a custom network

```bash
python3 netscan.py 10.0.2.0/24
```

---

### Display help

```bash
python3 netscan.py --help
```

---

## 🔄 Project Workflow

```
Start
   │
   ▼
Detect Local IP Address
   │
   ▼
Calculate Network Range
   │
   ▼
Generate Host IP Addresses
   │
   ▼
Send ICMP Ping Requests
   │
   ▼
Collect Active Hosts
   │
   ▼
Display Online Devices
```

---

##  Multithreading

The scanner uses:

```python
ThreadPoolExecutor(max_workers=100)
```

This enables multiple ping requests to execute simultaneously, significantly improving scanning speed.

---

## 📷 Sample Output

```text
Scanning network: 10.0.2.0/24

Online hosts:
10.0.2.2
10.0.2.3
10.0.2.15
```

---

##  Commands Used

Run the scanner:

```bash
python3 netscan.py
```

Scan a custom subnet:

```bash
python3 netscan.py 192.168.1.0/24
```

Display help:

```bash
python3 netscan.py --help
```

---

##  Advantages

- Easy to use
- Lightweight
- Fast scanning using multithreading
- Works on Linux and Windows
- No third-party Python packages required

---

##  Limitations

- Detects hosts using ICMP Ping only
- Devices blocking ping may not appear
- Does not perform port scanning
- Does not capture network packets
- Does not identify operating systems

---

##  Future Improvements

- Port scanning
- MAC address detection
- Hostname resolution
- Export scan results to CSV
- GUI version using Tkinter or PyQt
- Service detection (HTTP, SSH, FTP, etc.)

---
