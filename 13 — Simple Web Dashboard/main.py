# 13_web_dashboard/main.py

import network
import socket
import time

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

start_time = time.time()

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

    uptime = time.time() - start_time

    html = """HTTP/1.1 200 OK

    <html>
    <h1>ESP Dashboard</h1>
    <p>Device Uptime: {} seconds</p>
    </html>
    """.format(int(uptime))

    client.send(html)
    client.close()