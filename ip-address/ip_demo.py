#!/usr/bin/env python3

import socket
import struct

def get_my_ips():
    print("=" * 60)
    print("1. YOUR IP ADDRESSES")
    print("=" * 60)
    
    hostname = socket.gethostname()
    print(f"Hostname: {hostname}")
    
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        print(f"Local/Private IP: {local_ip}")
    finally:
        s.close()
    
    print(f"Loopback IP: 127.0.0.1 (localhost - only this machine)")
    print()

def dns_resolution_demo():
    print("=" * 60)
    print("2. DNS RESOLUTION (Domain → IP)")
    print("=" * 60)
    
    domains = ["google.com", "github.com", "amazon.com"]
    
    for domain in domains:
        try:
            ip = socket.gethostbyname(domain)
            print(f"{domain:20} → {ip}")
        except socket.gaierror as e:
            print(f"{domain:20} → Error: {e}")
    
    print("\nReverse DNS (IP → Domain):")
    try:
        hostname, _, _ = socket.gethostbyaddr("8.8.8.8")
        print(f"8.8.8.8 → {hostname}")
    except socket.herror:
        print("8.8.8.8 → dns.google (reverse lookup blocked)")
    print()

def ip_structure_demo():
    print("=" * 60)
    print("3. IP ADDRESS STRUCTURE")
    print("=" * 60)
    
    ip = "192.168.1.189"
    
    octets = ip.split(".")
    print(f"IP Address: {ip}")
    print(f"Octets: {octets}")
    
    print("\nBinary breakdown:")
    binary_parts = []
    for i, octet in enumerate(octets):
        binary = format(int(octet), '08b')
        binary_parts.append(binary)
        print(f"  {octet:>3} = {binary}")
    
    full_binary = ".".join(binary_parts)
    print(f"\nFull 32-bit: {full_binary}")
    
    ip_int = struct.unpack("!I", socket.inet_aton(ip))[0]
    print(f"As integer: {ip_int}")
    print()

def subnet_demo():
    print("=" * 60)
    print("4. SUBNET MASK EXPLAINED")
    print("=" * 60)
    
    ip = "192.168.1.189"
    subnet = "255.255.255.0"
    
    ip_int = struct.unpack("!I", socket.inet_aton(ip))[0]
    subnet_int = struct.unpack("!I", socket.inet_aton(subnet))[0]
    
    network_int = ip_int & subnet_int
    network = socket.inet_ntoa(struct.pack("!I", network_int))
    
    broadcast_int = network_int | (~subnet_int & 0xFFFFFFFF)
    broadcast = socket.inet_ntoa(struct.pack("!I", broadcast_int))
    
    host_int = ip_int & (~subnet_int & 0xFFFFFFFF)
    
    print(f"IP Address:      {ip}")
    print(f"Subnet Mask:     {subnet} (/24)")
    print(f"Network Address: {network} (identifies your network)")
    print(f"Broadcast:       {broadcast} (sends to all hosts)")
    print(f"Host ID:         {host_int} (your device on this network)")
    print(f"Usable IPs:      {network.rsplit('.', 1)[0]}.1 - {network.rsplit('.', 1)[0]}.254")
    print(f"Total hosts:     254 (256 - network - broadcast)")
    print()

def server_demo():
    print("=" * 60)
    print("5. SIMPLE SERVER (See connections)")
    print("=" * 60)
    
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    server.bind(("0.0.0.0", 8888))
    server.listen(1)
    server.settimeout(0.5)
    
    print("Server listening on 0.0.0.0:8888")
    print("(0.0.0.0 means ALL network interfaces)")
    print()
    
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(("127.0.0.1", 8888))
    
    try:
        conn, addr = server.accept()
        print(f"Connection received!")
        print(f"  Client IP: {addr[0]}")
        print(f"  Client Port: {addr[1]} (random high port)")
        print(f"  Server sees: {addr[0]}:{addr[1]}")
        conn.close()
    except socket.timeout:
        pass
    
    client.close()
    server.close()
    print()

def port_demo():
    print("=" * 60)
    print("6. PORT NUMBERS")
    print("=" * 60)
    
    print("IP = Street Address, Port = Apartment Number")
    print()
    print("Well-known ports (0-1023):")
    ports = {
        20: "FTP (data)",
        21: "FTP (control)", 
        22: "SSH",
        23: "Telnet",
        25: "SMTP (email)",
        53: "DNS",
        80: "HTTP",
        443: "HTTPS",
        3306: "MySQL",
        5432: "PostgreSQL",
        6379: "Redis",
        27017: "MongoDB"
    }
    
    for port, service in ports.items():
        print(f"  :{port:<5} → {service}")
    print()

def port_scanner_demo():
    print("=" * 60)
    print("7. PORT SCANNER (What's running on your machine?)")
    print("=" * 60)
    
    host = "127.0.0.1"
    common_ports = [22, 80, 443, 3000, 5000, 8000, 8080, 8888, 3306, 5432]
    
    print(f"Scanning {host}...")
    print()
    
    for port in common_ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.1)
        result = sock.connect_ex((host, port))
        status = "OPEN" if result == 0 else "closed"
        if result == 0:
            print(f"  Port {port:>5}: {status}")
        sock.close()
    
    print("\n(Only showing open ports)")
    print()

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("   IP ADDRESS DEMO - Real Implementation")
    print("=" * 60 + "\n")
    
    get_my_ips()
    dns_resolution_demo()
    ip_structure_demo()
    subnet_demo()
    server_demo()
    port_demo()
    port_scanner_demo()
    
    print("=" * 60)
    print("Demo complete! Now you understand IP addresses.")
    print("=" * 60)
