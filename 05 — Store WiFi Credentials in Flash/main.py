# 05_store_wifi_credentials/main.py

import json

config = {
    "ssid": "YOUR_WIFI_NAME",
    "password": "YOUR_WIFI_PASSWORD"
}

with open("wifi_config.json", "w") as file:
    json.dump(config, file)

print("Credentials saved to flash")