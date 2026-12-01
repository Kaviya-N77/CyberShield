import os

log_file = "/var/log/suricata/fast.log"

print("================================")
print(" CYBER SHIELD - LOG MONITOR")
print("================================")

if os.path.exists(log_file):
    with open(log_file, "r") as file:
        logs = file.readlines()

    print("Total Security Alerts:", len(logs))

    print("\nRecent Security Events:")

    if logs:
        for log in logs[-5:]:
            print(log)
    else:
        print("No security alerts detected yet.")

else:
    print("Suricata log file not found.")

print("\nMonitoring Check Completed!")
