# 11_local_web_server/main.py

import network
import socket
import time

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

if not wifi.isconnected():
    wifi.connect(SSID, PASSWORD)
    while not wifi.isconnected():
        time.sleep(1)

print("Connected:", wifi.ifconfig()[0])

addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]

server = socket.socket()
server.bind(addr)
server.listen(1)

print("Web server running...")

while True:
    client, address = server.accept()
    print("Client connected:", address)

    request = client.recv(1024)

    response = """HTTP/1.1 200 OK

Hello from ESP Web Server
"""

    client.send(response)
    client.close()