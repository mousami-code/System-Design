# IP Address

## What is an IP Address?

An IP (Internet Protocol) address is a unique numerical identifier assigned to every device connected to a network. It serves two main purposes:

1. **Identification** - Uniquely identifies a device on a network
2. **Location Addressing** - Provides a way to locate and route data to that device

## Types of IP Addresses

### IPv4 (Internet Protocol version 4)

- 32-bit address
- Format: `192.168.1.100`
- 4 octets separated by dots
- Each octet ranges from 0-255
- Total addresses: ~4.3 billion

### IPv6 (Internet Protocol version 6)

- 128-bit address
- Format: `2001:0db8:85a3:0000:0000:8a2e:0370:7334`
- Created to solve IPv4 exhaustion
- Total addresses: 340 undecillion

## IP Address Classes

| Class | Range | Default Subnet | Use |
|-------|-------|----------------|-----|
| A | 1.0.0.0 - 126.255.255.255 | 255.0.0.0 | Large networks |
| B | 128.0.0.0 - 191.255.255.255 | 255.255.0.0 | Medium networks |
| C | 192.0.0.0 - 223.255.255.255 | 255.255.255.0 | Small networks |
| D | 224.0.0.0 - 239.255.255.255 | N/A | Multicast |
| E | 240.0.0.0 - 255.255.255.255 | N/A | Experimental |

## Private vs Public IP Addresses

### Private IP Ranges (Not routable on internet)

```
10.0.0.0    - 10.255.255.255   (Class A)
172.16.0.0  - 172.31.255.255   (Class B)
192.168.0.0 - 192.168.255.255  (Class C)
```

### Public IP

- Globally unique
- Assigned by ISP
- Routable on the internet

## Key Concepts

### Subnet Mask

Divides an IP address into network and host portions.

```
IP Address:    192.168.1.189
Subnet Mask:   255.255.255.0 (/24)
               ↓
Network Part:  192.168.1.0   (first 24 bits)
Host Part:     .189          (last 8 bits)
```

### NAT (Network Address Translation)

Translates private IPs to public IPs, allowing multiple devices to share one public IP.

```
Device 1 (192.168.1.10) ──┐
Device 2 (192.168.1.11) ──┼──→ Router ──→ Internet (203.0.113.50)
Device 3 (192.168.1.12) ──┘     (NAT)
```

### DNS (Domain Name System)

Converts human-readable domain names to IP addresses.

```
google.com → 142.250.138.101
github.com → 140.82.114.4
```

### Ports

Allow multiple applications to use the network simultaneously on the same IP.

| Port | Service |
|------|---------|
| 22 | SSH |
| 53 | DNS |
| 80 | HTTP |
| 443 | HTTPS |
| 3306 | MySQL |
| 5432 | PostgreSQL |

## How to Run the Demo

```bash
python3 ip_demo.py
```

## Sample Output

```
============================================================
   IP ADDRESS DEMO - Real Implementation
============================================================

============================================================
1. YOUR IP ADDRESSES
============================================================
Hostname: Mousamis-MacBook-Air.local
Local/Private IP: 192.168.1.189
Loopback IP: 127.0.0.1 (localhost - only this machine)

============================================================
2. DNS RESOLUTION (Domain → IP)
============================================================
google.com           → 142.250.138.101
github.com           → 140.82.114.4
amazon.com           → 98.87.170.74

Reverse DNS (IP → Domain):
8.8.8.8 → dns.google

============================================================
3. IP ADDRESS STRUCTURE
============================================================
IP Address: 192.168.1.189
Octets: ['192', '168', '1', '189']

Binary breakdown:
  192 = 11000000
  168 = 10101000
    1 = 00000001
  189 = 10111101

Full 32-bit: 11000000.10101000.00000001.10111101
As integer: 3232235965

============================================================
4. SUBNET MASK EXPLAINED
============================================================
IP Address:      192.168.1.189
Subnet Mask:     255.255.255.0 (/24)
Network Address: 192.168.1.0 (identifies your network)
Broadcast:       192.168.1.255 (sends to all hosts)
Host ID:         189 (your device on this network)
Usable IPs:      192.168.1.1 - 192.168.1.254
Total hosts:     254 (256 - network - broadcast)

============================================================
5. SIMPLE SERVER (See connections)
============================================================
Server listening on 0.0.0.0:8888
(0.0.0.0 means ALL network interfaces)

Connection received!
  Client IP: 127.0.0.1
  Client Port: 52383 (random high port)
  Server sees: 127.0.0.1:52383

============================================================
6. PORT NUMBERS
============================================================
IP = Street Address, Port = Apartment Number

Well-known ports (0-1023):
  :20    → FTP (data)
  :21    → FTP (control)
  :22    → SSH
  :23    → Telnet
  :25    → SMTP (email)
  :53    → DNS
  :80    → HTTP
  :443   → HTTPS
  :3306  → MySQL
  :5432  → PostgreSQL
  :6379  → Redis
  :27017 → MongoDB

============================================================
7. PORT SCANNER (What's running on your machine?)
============================================================
Scanning 127.0.0.1...

  Port  5000: OPEN

(Only showing open ports)

============================================================
Demo complete! Now you understand IP addresses.
============================================================
```

## Data Flow Example

```
Your Device (192.168.1.189)
        ↓
    Router/NAT (translates to public IP)
        ↓
    ISP Network
        ↓
    Internet Backbone (multiple hops)
        ↓
    Destination Server (142.250.138.101 - Google)
```

## Common Commands

```bash
# Get your local IP (macOS)
ipconfig getifaddr en0

# Get your public IP
curl ifconfig.me

# DNS lookup
nslookup google.com

# See all network interfaces
ifconfig

# Trace route to destination
traceroute google.com
```
