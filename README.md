# Simple Port Scanner

A lightweight, multithreaded TCP port scanner written in Python. Built as a learning project to understand socket programming, concurrency, and CLI tool design in Python.

## Features

- TCP connect scanning via Python's built-in `socket` module
- Concurrent scanning using `ThreadPoolExecutor` (default: 100 workers)
- Basic service name mapping for common ports (FTP, SSH, HTTP, HTTPS, RDP)
- Input validation and error handling (invalid port ranges, invalid targets, graceful interrupt handling)

## Requirements

- Python 3.x (no external dependencies)

## Usage

```bash
python3 portScanner.py <target-ip> --ports <start-end>
```

Example:

```bash
python3 portScanner.py scanme.nmap.org --ports 1-10000
```

Output:
```
Port 22 is open -> SSH
Port 80 is open -> HTTP
Port 9929 is open -> unknown service
```

If `--ports` is omitted, the scanner defaults to ports 1-1000.

## Limitations

This is a learning project, not a replacement for tools like Nmap. Notably missing:

- No UDP scanning (TCP only)
- No service version detection or OS fingerprinting
- No stealth/SYN scanning (uses full TCP connect, which is more easily logged)
- Fixed thread pool size (100), not dynamically configurable via CLI

## What I learned

Building this project deepened my understanding of TCP handshakes and how tools like Nmap work under the hood, Python's `socket` module for low-level network programming, concurrency in Python (threading vs. the GIL, and why I/O-bound tasks benefit from it), and defensive coding practices (input validation, exception handling for malformed input and unreachable hosts).
