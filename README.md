**# PRODIGY\_CS\_05 - Network Packet Analyzer (Sniffer)**



\## Objective

Develop a simple packet sniffer that captures network packets and displays:

\- Source IP

\- Destination IP

\- Protocol number

\- TCP/UDP ports (if present)



\## Tools

\- Python 3.x

\- Scapy

\- Npcap (WinPcap-compatible driver for Windows)



\## How to run



**1. Install dependencies:**

&nbsp;  

&nbsp;  python -m pip install scapy



On Windows, also install Npcap in WinPcap-compatible mode.



**2. Run the sniffer on your own machine / lab network:**



&nbsp;   python packet\_sniffer.py



**3. Generate traffic (open a website, ping, etc.) and observe output like:**



&nbsp; 192.168.1.4 -> 142.250.182.100 proto=6 | TCP sport=51432 dport=443 

&nbsp; 10.0.0.5 -> 8.8.8.8 proto=17 | UDP sport=52234 dport=53



**Ethics \& Safety**



Use this tool only on networks you own or have explicit permission to test.



Do not capture or share sensitive traffic.



This sniffer is built for educational and learning purposes.



**What I learned**



Basics of IP/TCP/UDP headers.



Using Scapy to capture live packets.



Extracting useful information (IPs, ports, protocols) from each packet.



**Evidence**



Screenshots are in the /screenshots folder.

