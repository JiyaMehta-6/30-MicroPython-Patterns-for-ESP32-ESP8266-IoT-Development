# 06_http_get/main.py

import network
import time
import urequests

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

if not wifi.isconnected():
    print("Connecting to WiFi...")
    wifi.connect(SSID, PASSWORD)

    while not wifi.isconnected():
        time.sleep(1)

print("Connected")

url = "http://httpbin.org/get"

response = urequests.get(url)

print("Status:", response.status_code)
print("Response:", response.text)

response.close()