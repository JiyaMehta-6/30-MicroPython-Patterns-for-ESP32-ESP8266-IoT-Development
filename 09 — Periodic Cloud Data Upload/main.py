# 09_periodic_cloud_upload/main.py

import network
import time
import urequests
import json

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

if not wifi.isconnected():
    wifi.connect(SSID, PASSWORD)

    while not wifi.isconnected():
        time.sleep(1)

print("Connected")

url = "http://httpbin.org/post"

while True:

    payload = {
        "device": "esp32",
        "value": 42
    }

    response = urequests.post(url, json=payload)

    print("Uploaded data")
    print("Status:", response.status_code)

    response.close()

    time.sleep(10)