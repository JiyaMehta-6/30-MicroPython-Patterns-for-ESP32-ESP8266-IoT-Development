# 04_device_config_ap/main.py

import network

ap = network.WLAN(network.AP_IF)

ap.active(True)

ap.config(
    essid="ESP_Config_Device",
    password="12345678"
)

while not ap.active():
    pass

print("Access Point Started")
print("Connect to: ESP_Config_Device")
print("Device IP:", ap.ifconfig()[0])