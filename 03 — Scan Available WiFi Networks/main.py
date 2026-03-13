# 03_wifi_scan/main.py

import network

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

print("Scanning networks...\n")

networks = wifi.scan()

for net in networks:

    ssid = net[0].decode()
    rssi = net[3]

    print("Network:", ssid)
    print("Signal Strength:", rssi)
    print("-----------------------")