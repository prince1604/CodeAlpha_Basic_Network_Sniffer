# Task 1: Basic Network Sniffer

This is a Python script that uses `scapy` to capture network traffic and print out basic information, such as the source and destination IP addresses, the protocol being used (TCP, UDP, ICMP), and a snippet of the packet payload.

## Requirements

1. Python 3.x
2. `scapy` library

Install `scapy` using pip:
```bash
pip install scapy
```
*(On Windows, you may also need to install Npcap or WinPcap for Scapy to work properly.)*

## How to run

Since packet sniffing requires reading from network interfaces in promiscuous mode, you must run this script with **administrative/root privileges**.

**On Windows (Command Prompt as Administrator):**
```bash
python sniffer.py
```

**On Linux/macOS:**
```bash
sudo python3 sniffer.py
```
