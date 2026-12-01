import subprocess

target = "127.0.0.1"

print("================================")
print("     CYBER SHIELD")
print("     NETWORK SCANNER")
print("================================")

print("Scanning:", target)

result = subprocess.run(
    ["nmap", "-sV", target],
    capture_output=True,
    text=True
)

print(result.stdout)

report_path = "/home/kali/CyberShield/scans/python_scan.txt"

with open(report_path, "w") as file:
    file.write(result.stdout)

print("Scan report saved successfully!")
print("Report location:", report_path)
