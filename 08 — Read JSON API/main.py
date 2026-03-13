# 08_read_json_api/main.py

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

url = "http://httpbin.org/json"

response = urequests.get(url)

data = response.json()

print("JSON Data:")
print(data)

response.close()