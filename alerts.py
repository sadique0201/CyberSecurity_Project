from collections import Counter

def generate_alerts(ip_list):
    counts = Counter(ip_list)
    for ip, count in counts.items():
        if count > 5:
            print(f"ALERT: Possible brute-force attack from {ip}")

# Example usage
ips = ["192.168.1.10"] * 7
generate_alerts(ips)
