# 15_device_config_web/main.py

import network
import socket
import time

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

device_name = "ESP_Device"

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
    request = client.recv(1024).decode()

    if "name=" in request:
        start = request.find("name=") + 5
        end = request.find(" ", start)
        device_name = request[start:end]

    html = """HTTP/1.1 200 OK

    <html>
    <h1>Device Config</h1>
    <p>Device Name: {}</p>
    <form>
        <input name="name">
        <input type="submit" value="Update">
    </form>
    </html>
    """.format(device_name)

    client.send(html)
    client.close()