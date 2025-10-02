import random
import time
from scapy.all import *
from scapy.layers.inet import IP, TCP
import struct

def create_realistic_http_transfer(png_file, output_pcap):
    with open(png_file, 'rb') as f:
        png_data = f.read()
    
    png_data = introduce_transmission_errors(png_data)
    with open("corrupted_image.png", "wb") as f:
        f.write(png_data)
    
    packets = []
    base_time = time.time()
    
    # TCP start
    syn = IP(src="192.168.1.100", dst="192.168.1.1") / \
          TCP(sport=12345, dport=80, flags="S", seq=1000)
    syn.time = base_time
    packets.append(syn)
    
    syn_ack = IP(src="192.168.1.1", dst="192.168.1.100") / \
              TCP(sport=80, dport=12345, flags="SA", seq=2000, ack=1001)
    syn_ack.time = base_time + 0.05
    packets.append(syn_ack)
    
    ack = IP(src="192.168.1.100", dst="192.168.1.1") / \
          TCP(sport=12345, dport=80, flags="A", seq=1001, ack=2001)
    ack.time = base_time + 0.1
    packets.append(ack)
    
    # HTTP req
    http_request = (
        "GET /secret_image.png HTTP/1.1\r\n"
        "Host: target.ctf.com\r\n"
        "User-Agent: SecretAgent/1.0\r\n"
        "Authorization: Bearer SSdtIEFkbWluIFB3bnkh\r\n"
        "\r\n"
    )
    
    req_pkt = IP(src="192.168.1.100", dst="192.168.1.1") / \
              TCP(sport=12345, dport=80, flags="PA", seq=1001, ack=2001) / \
              Raw(load=http_request)
    req_pkt.time = base_time + 0.15
    packets.append(req_pkt)
    
    # HTTP splices
    response_header = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: image/png\r\n"
        f"Content-Length: {len(png_data)}\r\n"
        "X-Secret-Flag: fallctf{w1r3sh4rk_is_ez_huh}\r\n" # flag for WireShark intro
        "Cache-Control: no-store\r\n"
        "\r\n"
    )
    
    resp_header_pkt = IP(src="192.168.1.1", dst="192.168.1.100") / \
                      TCP(sport=80, dport=12345, flags="PA", seq=2001, ack=1001+len(http_request)) / \
                      Raw(load=response_header)
    resp_header_pkt.time = base_time + 0.2
    packets.append(resp_header_pkt)

    seq_num = 2001 + len(response_header)
    chunk_size = 1460
    packet_time = base_time + 0.25
    
    for i in range(0, len(png_data), chunk_size):
        chunk = png_data[i:i+chunk_size]
    
        delay = random.uniform(0.001, 0.05)
        packet_time += delay
        
        if random.random() < 0.05:
            # corrupted http packet
            dup_ack = IP(src="192.168.1.100", dst="192.168.1.1") / \
                    TCP(sport=12345, dport=80, flags="A", 
                        seq=1001+len(http_request), ack=seq_num)
            dup_ack.time = packet_time + 0.01
            packets.append(dup_ack)
            packet_time = packet_time + 0.08
            
        pkt = IP(src="192.168.1.1", dst="192.168.1.100") / \
            TCP(sport=80, dport=12345, flags="PA", seq=seq_num, ack=1001+len(http_request)) / \
            Raw(load=chunk)
        pkt.time = packet_time
        packets.append(pkt)

        normal_ack = IP(src="192.168.1.100", dst="192.168.1.1") / \
                    TCP(sport=12345, dport=80, flags="A", 
                        seq=1001+len(http_request), ack=seq_num+len(chunk))
        normal_ack.time = packet_time + 0.01
        packets.append(normal_ack)
        
        seq_num += len(chunk)
    
    # TCP close
    fin_pkt = IP(src="192.168.1.1", dst="192.168.1.100") / \
              TCP(sport=80, dport=12345, flags="FA", seq=seq_num, ack=1001+len(http_request))
    fin_pkt.time = packet_time + 0.1
    packets.append(fin_pkt)
    
    wrpcap(output_pcap, packets)
    print(f"Created realistic PCAP: {output_pcap}")

def introduce_transmission_errors(data):
    """mock potential error, recoverable"""
    data = bytearray(data)
    
    pos = 8
    while pos < len(data) - 12:
        length = struct.unpack('>I', data[pos:pos+4])[0]
        # chunk_type = data[pos+4:pos+8]
        # if chunk_type == b'IDAT':
            #  damage IDAT's CRC
        if random.random() < 0.1:
            # Introduce error in CRC
            crc_pos = pos + 8 + length
            for i in range(4):
                data[crc_pos + i] ^= random.getrandbits(8)
            
        pos += 12 + length
    
    return bytes(data)

if __name__ == "__main__":
    create_realistic_http_transfer('1.png', 'realistic_http_transfer.pcap')