# 02_wifi_reconnect/main.py

import network
import time

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)


def connect():
    if not wifi.isconnected():
        print("Attempting connection...")
        wifi.connect(SSID, PASSWORD)

        retries = 10

        while not wifi.isconnected() and retries > 0:
            print("Waiting for connection...")
            time.sleep(1)
            retries -= 1

    if wifi.isconnected():
        print("Connected:", wifi.ifconfig()[0])
    else:
        print("Failed to connect")


connect()

while True:

    if not wifi.isconnected():
        print("WiFi lost. Reconnecting...")
        connect()

    time.sleep(5)