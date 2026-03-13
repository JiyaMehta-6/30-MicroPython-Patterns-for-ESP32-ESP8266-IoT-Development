# 10_rest_client/main.py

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

base_url = "http://httpbin.org"

# GET request
get_response = urequests.get(base_url + "/get")
print("GET status:", get_response.status_code)
get_response.close()

# POST request
post_data = {"device": "esp32", "status": "active"}

post_response = urequests.post(base_url + "/post", json=post_data)
print("POST status:", post_response.status_code)
post_response.close()