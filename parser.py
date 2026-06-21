import re

def parse_logs(file_path):
    with open(file_path, 'r') as f:
        for line in f:
            if "Failed password" in line:
                ip = re.search(r'from (\d+\.\d+\.\d+\.\d+)', line)
                if ip:
                    print(f"Failed login attempt from {ip.group(1)}")

if __name__ == "__main__":
    parse_logs("logs/auth.log")
