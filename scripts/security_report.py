import os
from datetime import datetime

log_file = "/var/log/suricata/fast.log"
report_folder = "/home/kali/CyberShield/reports"

print("=" * 45)
print("       CYBER SHIELD SECURITY REPORT")
print("=" * 45)

if os.path.exists(log_file):

    with open(log_file, "r") as file:
        alerts = file.readlines()

    report = []

    report.append("CYBER SHIELD - SECURITY REPORT")
    report.append("=" * 40)
    report.append("Generated: " + str(datetime.now()))
    report.append("Total Security Alerts: " + str(len(alerts)))
    report.append("")

    if alerts:
        report.append("RECENT SECURITY EVENTS")
        report.append("-" * 40)

        for alert in alerts[-20:]:
            report.append(alert.strip())
    else:
        report.append("No security alerts detected.")

    os.makedirs(report_folder, exist_ok=True)

    report_path = report_folder + "/security_report.txt"

    with open(report_path, "w") as file:
        file.write("\n".join(report))

    print("Total Alerts:", len(alerts))
    print("\nSecurity report generated successfully!")
    print("Report location:", report_path)

else:
    print("Suricata alert log not found!")
