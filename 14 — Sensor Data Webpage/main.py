# 14_sensor_webpage/main.py

import network
import socket
import time
import random

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

if not wifi.isconnected():
    wifi.connect(SSID, PASSWORD)
    while not wifi.isconnected():
        time.sleep(1)

addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]

server = socket.socket()
server.bind(addr)
server.listen(1)

while True:

    client, addr = server.accept()
    request = client.recv(1024)

    sensor_value = random.randint(20, 35)

    html = """HTTP/1.1 200 OK

    <html>
    <h1>Temperature Monitor</h1>
    <p>Temperature: {} C</p>
    </html>
    """.format(sensor_value)

    client.send(html)
    client.close()