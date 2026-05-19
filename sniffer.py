from scapy.all import sniff, IP, TCP, UDP, ICMP

def packet_callback(packet):
    # Check if the packet has an IP layer
    if IP in packet:
        ip_src = packet[IP].src
        ip_dst = packet[IP].dst
        protocol = packet[IP].proto
        
        payload = b""
        # Determine the protocol
        proto_name = "Unknown"
        if protocol == 6:
            proto_name = "TCP"
            if TCP in packet:
                payload = bytes(packet[TCP].payload)
        elif protocol == 17:
            proto_name = "UDP"
            if UDP in packet:
                payload = bytes(packet[UDP].payload)
        elif protocol == 1:
            proto_name = "ICMP"
            if ICMP in packet:
                payload = bytes(packet[ICMP].payload)
        else:
            payload = bytes(packet[IP].payload)
            
        print(f"[{proto_name}] {ip_src} -> {ip_dst}")
        
        # Print payload snippet if available (first 50 bytes)
        if payload:
            print(f"Payload: {payload[:50]}")
        print("-" * 50)

if __name__ == "__main__":
    print("Starting network sniffer...")
    print("Press Ctrl+C to stop.")
    # Requires administrative/root privileges to capture packets
    sniff(prn=packet_callback, store=False)
