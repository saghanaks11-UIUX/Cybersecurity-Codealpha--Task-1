# Network Packet Analyzer using Python & Scapy

A simple Network Packet Analyzer built with Python and Scapy that captures live network traffic and displays packet information such as source IP, destination IP, protocol, and payload.

## Features

- Capture live network packets
- Display Source IP Address
- Display Destination IP Address
- Detect Protocol (TCP/UDP/ICMP)
- Show Packet Summary
- Lightweight and Easy to Use

## Technologies Used

- Python 3
- Scapy

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/network-packet-analyzer.git
```

Navigate to the project

```bash
cd network-packet-analyzer
```

Install dependencies

```bash
pip install -r requirements.txt
```

## Run

Linux

```bash
sudo python packet_sniffer.py
```

Windows

```bash
python packet_sniffer.py
```

## Example Output

```
Source IP      : 192.168.1.10
Destination IP : 142.250.182.14
Protocol        : TCP
Packet Length   : 74 bytes
-----------------------------------
```

## Learning Outcomes

- Network Packet Analysis
- Python Programming
- Scapy Library
- Network Protocols
- Cybersecurity Fundamentals

## Future Improvements

- Save captured packets to PCAP
- GUI using Tkinter
- Packet Filtering
- Export to CSV
- Real-time Traffic Statistics

## License

MIT License
