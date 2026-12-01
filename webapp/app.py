
from flask import Flask, render_template, jsonify
import json
import os
import subprocess

app = Flask(__name__)

# Suricata EVE JSON log location
LOG_FILE = "/var/log/suricata/eve.json"


# Read the latest Suricata alerts
def get_alerts():
    alerts = []

    try:
        if not os.path.exists(LOG_FILE):
            return alerts

        with open(LOG_FILE, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    event = json.loads(line)

                    if event.get("event_type") != "alert":
                        continue

                    alert_data = event.get("alert", {})

                    alerts.append({
                        "timestamp": event.get("timestamp", "Unknown"),
                        "source_ip": event.get("src_ip", "Unknown"),
                        "destination_ip": event.get("dest_ip", "Unknown"),
                        "protocol": event.get("proto", "Unknown"),
                        "signature": alert_data.get("signature", "Unknown"),
                        "severity": alert_data.get("severity", "Unknown"),
                        "signature_id": alert_data.get("signature_id", "Unknown"),
                        "action": alert_data.get("action", "Unknown")
                    })

                except (json.JSONDecodeError, TypeError):
                    continue

    except (OSError, PermissionError) as error:
        print("Alert log error:", error)

    # Return the latest 20 alerts, newest first
    return alerts[-20:][::-1]


# Check Suricata service status
def check_suricata_status():
    try:
        result = subprocess.run(
            ["systemctl", "is-active", "suricata"],
            capture_output=True,
            text=True,
            timeout=10
        )

        return result.stdout.strip() == "active"

    except (subprocess.TimeoutExpired, OSError):
        return False


# Main dashboard
@app.route("/")
def home():
    alerts = get_alerts()

    return render_template(
        "index.html",
        total_alerts=len(alerts),
        alerts=alerts
    )


# Security alerts API
@app.route("/api/alerts")
def alerts_api():
    alerts = get_alerts()

    return jsonify({
        "total_alerts": len(alerts),
        "alerts": alerts
    })


# Threat severity summary API
@app.route("/api/severity")
def severity_summary():
    alerts = get_alerts()

    summary = {
        "high": 0,
        "medium": 0,
        "low": 0
    }

    for alert in alerts:
        severity = str(alert.get("severity", ""))

        if severity == "1":
            summary["high"] += 1
        elif severity == "2":
            summary["medium"] += 1
        elif severity == "3":
            summary["low"] += 1

    return jsonify(summary)


# Suricata status API
@app.route("/api/suricata")
def suricata_status():
    active = check_suricata_status()

    return jsonify({
        "status": "ACTIVE" if active else "INACTIVE",
        "active": active
    })


# Firewall status API
@app.route("/api/firewall")
def firewall_status():
    try:
        result = subprocess.run(
            ["sudo", "-n", "ufw", "status"],
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stdout.strip()

        if "Status: active" in output:
            status = "ACTIVE"
        elif "Status: inactive" in output:
            status = "INACTIVE"
        else:
            status = "UNKNOWN"

        return jsonify({
            "status": status,
            "details": output,
            "error": result.stderr.strip()
        })

    except subprocess.TimeoutExpired:
        return jsonify({
            "status": "ERROR",
            "error": "Firewall check timed out"
        }), 500

    except OSError as error:
        return jsonify({
            "status": "ERROR",
            "error": str(error)
        }), 500


# Network security scan API
@app.route("/api/scan")
def network_scan():
    try:
        result = subprocess.run(
            ["nmap", "-sV", "127.0.0.1"],
            capture_output=True,
            text=True,
            timeout=60
        )

        return jsonify({
            "status": "SUCCESS" if result.returncode == 0 else "ERROR",
            "results": result.stdout,
            "error": result.stderr
        })

    except subprocess.TimeoutExpired:
        return jsonify({
            "status": "ERROR",
            "error": "Network scan timed out"
        }), 500

    except FileNotFoundError:
        return jsonify({
            "status": "ERROR",
            "error": "Nmap is not installed"
        }), 500

    except OSError as error:
        return jsonify({
            "status": "ERROR",
            "error": str(error)
        }), 500


# Start Flask application
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )

