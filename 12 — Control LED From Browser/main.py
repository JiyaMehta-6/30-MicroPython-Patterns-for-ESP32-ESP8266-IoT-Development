# 12_led_browser_control/main.py

import network
import socket
import time
from machine import Pin

led = Pin(2, Pin.OUT)

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

if not wifi.isconnected():
    wifi.connect(SSID, PASSWORD)
    while not wifi.isconnected():
        time.sleep(1)

print("IP:", wifi.ifconfig()[0])

addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)

while True:

    client, addr = server.accept()
    request = client.recv(1024).decode()

    if "/led/on" in request:
        led.value(1)

    if "/led/off" in request:
        led.value(0)

    html = """
    HTTP/1.1 200 OK

    <html>
    <h1>ESP LED Control</h1>
    <a href="/led/on">LED ON</a><br>
    <a href="/led/off">LED OFF</a>
    </html>
    """

    client.send(html)
    client.close()