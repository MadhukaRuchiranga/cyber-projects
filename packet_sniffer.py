from scapy.all import sniff,Raw

def show_packet(packet):
    if packet.haslayer(Raw):
        print(bytes(packet[Raw].load).decode("utf-8","ignore"))

sniff(filter="tcp port 80", prn=show_packet,count=10)