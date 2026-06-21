# Network Information Collector

A Python tool that gathers network and system information from the local machine and generates a JSON report.

## Features

- Retrieve hostname
- Retrieve local IP address
- Retrieve MAC address
- Enumerate network interfaces
- Collect operating system information
- Export results to JSON

## Skills Demonstrated

- Python Programming
- System Administration
- Network Analysis
- JSON Data Handling
- Modular Software Design

## Installation

### Clone Repository

```bash
git clone https://github.com/dhillon65/network-info-collector.git
cd network-info-collector
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

```bash
python network_info_collector.py
```

## Example Output

```text
==================================================
      Network Information Collector
==================================================

Hostname: DESKTOP-ABC123
Operating System: Windows
OS Version: 10.0.22631
Machine Architecture: AMD64

Local IP Address: 192.168.1.100
MAC Address: 00:1A:2B:3C:4D:5E

Network Interfaces:

Wi-Fi
  - IPv4: 192.168.1.100

Ethernet
  - IPv4: 10.0.0.5

==================================================
```

## Generated Report

Example JSON output:

```json
{
    "system_information": {
        "hostname": "DESKTOP-ABC123",
        "os": "Windows",
        "os_version": "10.0.22631",
        "architecture": "AMD64"
    },
    "network_information": {
        "local_ip": "192.168.1.100",
        "mac_address": "00:1A:2B:3C:4D:5E"
    }
}
```

## Run Tests

```bash
python -m unittest discover tests
```

## Project Structure

```text
network-info-collector/
│
├── collector/
│   ├── __init__.py
│   ├── network_info.py
│   ├── report_generator.py
│   └── system_info.py
│
├── reports/
│
├── tests/
│   ├── test_network.py
│   └── test_system.py
│
├── network_info_collector.py
├── requirements.txt
├── README.md
└── .gitignore
```

## License

MIT License