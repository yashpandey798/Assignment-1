from datetime import datetime

# Simulated database
DEVICES_DB = [
    {"id": 1, "device_ip": "192.168.1.10", "device_details": "Router - Floor 1", "config_changed": True},
    {"id": 2, "device_ip": "192.168.1.20", "device_details": "Switch - Floor 2", "config_changed": False},
    {"id": 3, "device_ip": "192.168.1.30", "device_details": "Firewall - Main", "config_changed": True},
    {"id": 4, "device_ip": "192.168.1.40", "device_details": "Access Point", "config_changed": False},
]

def build_notification(device: dict) -> dict:
    return {
        "event": "CONFIG_CHANGED",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "device_id": device["id"],
        "device_ip": device["device_ip"],
        "device_details": device["device_details"],
        "message": "Device configuration has changed. Please review.",
        "severity": "WARNING"
    }

def check_and_notify():
    changed_devices = [d for d in DEVICES_DB if d["config_changed"]]

    if not changed_devices:
        return {
            "status": "OK",
            "message": "No config changes detected",
            "notifications": []
        }

    notifications = []
    for device in changed_devices:
        notif = build_notification(device)
        notifications.append(notif)
        # Reset flag
        device["config_changed"] = False

    return {
        "status": "NOTIFICATIONS_SENT",
        "count": len(notifications),
        "notifications": notifications
    }