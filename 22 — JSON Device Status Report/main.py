# 22_json_status_report/main.py

import json
import time

device_status = {
    "device": "esp32",
    "uptime": time.time(),
    "status": "running",
    "temperature": 25
}

json_payload = json.dumps(device_status)

print("Generated JSON:")
print(json_payload)