import os
import subprocess

while True:
    print("\n" + "=" * 45)
    print("       CYBER SHIELD SECURITY SYSTEM")
    print("=" * 45)

    print("1. Network Scanner")
    print("2. Firewall Status")
    print("3. Suricata Security Alerts")
    print("4. View Wireshark Capture")
    print("5. Exit")
    print("6. Generate Security Report")
    choice = input("\nEnter your choice: ")

    if choice == "1":
        print("\n[ NETWORK SCANNER ]")
        subprocess.run(["python3", "/home/kali/CyberShield/scripts/network_scanner.py"])

    elif choice == "2":
        print("\n[ FIREWALL STATUS ]")
        subprocess.run(["sudo", "ufw", "status", "verbose"])

    elif choice == "3":
        print("\n[ SURICATA SECURITY ALERTS ]")
        log_file = "/var/log/suricata/fast.log"

        if os.path.exists(log_file):
            with open(log_file, "r") as file:
                alerts = file.readlines()

            print("Total Alerts:", len(alerts))

            for alert in alerts[-10:]:
                print(alert, end="")
        else:
            print("Alert log not found.")

    elif choice == "4":
        print("\n[ WIRESHARK CAPTURE ]")
        capture = "/home/kali/CyberShield/scripts/CyberShield_Wireshark_Capture.pcapng"

        if os.path.exists(capture):
            print("Wireshark capture file found!")
            print(capture)
        else:
            print("Capture file not found.")

    elif choice == "6":
        print("\n[ GENERATING SECURITY REPORT ]")
        subprocess.run(["python3", "/home/kali/CyberShield/scripts/security_report.py"])

    elif choice == "5":
        print("\nCYBER SHIELD CLOSED.")
        break

    else:
        print("\nInvalid choice! Try again.")
