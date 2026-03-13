# 07_http_post/main.py

import network
import time
import urequests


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

data = {
    "device": "esp32",
    "temperature": 25,
    "status": "running"
}

response = urequests.post(url, json=data)

print("Status:", response.status_code)
print("Response:", response.text)

response.close()