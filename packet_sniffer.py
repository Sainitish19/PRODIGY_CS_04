from scapy.all import sniff, IP, TCP, UDP

def packet_callback(pkt):
    if IP in pkt:
        ip_layer = pkt[IP]
        src = ip_layer.src
        dst = ip_layer.dst
        proto = ip_layer.proto  # 6 = TCP, 17 = UDP, etc.

        line = f"{src} -> {dst} proto={proto}"

        if TCP in pkt:
            tcp_layer = pkt[TCP]
            line += f" | TCP sport={tcp_layer.sport} dport={tcp_layer.dport}"
        elif UDP in pkt:
            udp_layer = pkt[UDP]
            line += f" | UDP sport={udp_layer.sport} dport={udp_layer.dport}"

        print(line)

if __name__ == "__main__":
    print("Sniffing 30 packets on default interface… (Ctrl+C to stop)")
    sniff(prn=packet_callback, store=False, count=30)