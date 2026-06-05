import os
import re

# Clear terminal screen cleanly
os.system("cls" if os.name == "nt" else "clear")

# Open and read the entire log file at once
with open("target_log.txt", "r") as file:
    log_content = file.read()

print("=== INTEL EXTRACTION REPORT ===\n")

# 1. Extract IP Addresses
ip_addresses = re.findall(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", log_content)
for ip in ip_addresses:
    print(f"[+] IP Address Found: {ip}")

# 2. Extract Domains (Clearing up your pattern to make it clean)
domains = re.findall(r"\b[a-zA-Z0-9.-]+\.(?:com|org|mos)\b", log_content)
for domain in domains:
    print(f"[+] Domain Found:     {domain}")

# 3. Extract Emails
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", log_content)
for email in emails:
    print(f"[+] Email Found:      {email}")

# 4. Extract Phone Numbers (Your custom regex!)
phone_numbers = re.findall(r"\d{3}-\d{3}-\d{4}", log_content)
for phone in phone_numbers:
    print(f"[+] Phone Number:     {phone}")