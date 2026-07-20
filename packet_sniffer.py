from scapy.all import *

def process_packet(packet):
    if packet.haslayer(IP):
        print("=" * 50)
        print(f"Source IP      : {packet[IP].src}")
        print(f"Destination IP : {packet[IP].dst}")
        print(f"Protocol       : {packet[IP].proto}")
        print(f"Packet Length  : {len(packet)} bytes")

sniff(prn=process_packet, store=False)
