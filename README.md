# dhboss Port Scanner

A terminal-based Python port scanner with banner grabbing, built for educational and ethical hacking purposes.

---

## What It Does

Takes a target IP address and scans it for open ports. For every open port found it:

- Identifies the service running on it (SSH, HTTP, FTP, SMB etc.)
- Grabs the banner to reveal software version and OS information
- Prints results to the terminal
- Saves a full report to a `.txt` file

---

## Scan Modes

| Mode | Description |
|------|-------------|
| `fast` | Threaded scan across 1000 ports simultaneously |
| `common` | Scans 14 common ports at normal speed |
| `stealth` | Scans 14 common ports with a 1.5s delay between each — harder to detect |

---

## Requirements

- Linux
- Python 3

No external libraries required — uses Python standard library only.

---

## Installation

```bash
git clone https://github.com/dhboss/port-scanner.git
cd port-scanner
```

---

## Usage

```bash
python3 scanner.py -t <target_ip> -m <mode>
```

| Flag | Description |
|------|-------------|
| `-t` | Target IP address |
| `-m` | Scan mode: `fast`, `common`, or `stealth` |
| `-h` | Show help message |

---

## Example Commands

```bash
# Fast scan — 1000 ports with threading
python3 scanner.py -t 10.10.10.10 -m fast

# Common ports scan
python3 scanner.py -t 10.10.10.10 -m common

# Stealth scan — slow, harder to detect
python3 scanner.py -t 10.10.10.10 -m stealth
```

---

## Example Output

```
========================================
 dhboss Port Scanner
 Target: 10.10.10.10
 Mode: common
 Started: 2026-05-22 18:46:44
========================================
[+] Port 22 (SSH) is open
 Banner: SSH-2.0-OpenSSH_4.7p1 Debian-8ubuntu1
[+] Port 80 (HTTP) is open
 Banner: HTTP/1.1 400 Bad Request
========================================
 Scan Complete
 Open Ports Found: 2
========================================
```

Results are saved to `<target_ip>_portscan.txt`.

---

## Disclaimer

This tool is built for **educational purposes and ethical use only**. Only scan systems you have explicit permission to test. Unauthorized scanning is illegal.

---

Built by DHBOSS | CyberForge
