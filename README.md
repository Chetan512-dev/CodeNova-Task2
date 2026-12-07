# CodeNova Task 2 – Local Port & Service Inspector

## Project Overview
A Python-based tool that scans TCP ports on the local machine and identifies commonly used services. The scanner is designed for authorized local inspection and is restricted to `127.0.0.1`.

## Features
- Scans a user-defined port range
- Detects open TCP ports
- Identifies common services such as HTTP, HTTPS, SSH, MS-RPC, and SMB
- Configurable connection timeout
- Configurable number of worker threads
- Validates port numbers and scan ranges
- Handles socket errors and timeouts
- Displays results in a clean terminal table
- Restricts scanning to localhost

## Technologies Used
- Python
- Socket Programming
- `argparse`
- `concurrent.futures`

## How It Works
The program uses Python's `socket` module to attempt TCP connections to ports on `127.0.0.1`. The `connect_ex()` method checks whether a connection can be established. Open ports are collected and displayed with their protocol and recognized service name.

Threading is used to scan multiple ports concurrently, while the timeout setting prevents connection attempts from waiting indefinitely.

## Setup and Usage

Clone the repository and navigate into the project folder.

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Run a scan:

```powershell
python main.py --start 1 --end 1024
```

Scan a specific port:

```powershell
python main.py --start 8080 --end 8080
```

Set a custom timeout:

```powershell
python main.py --start 1 --end 1024 --timeout 0.1
```

View available options:

```powershell
python main.py --help
```

## Local Demonstration

Start a local HTTP test server in one terminal:

```powershell
python -m http.server 8080 --bind 127.0.0.1
```

In another terminal, run:

```powershell
python main.py --start 8080 --end 8080
```

The scanner should detect port 8080 as open and identify it as HTTP-Alt.

## Screenshot

Successful local scan:

![Successful local port scan](screenshots/scan_results.png)

## Ethical and Safety Boundaries
This tool is intended only for authorized local security inspection. It scans the fixed loopback address `127.0.0.1` and does not accept external IP addresses or domain names as scan targets. Use it responsibly for learning and testing on your own machine.