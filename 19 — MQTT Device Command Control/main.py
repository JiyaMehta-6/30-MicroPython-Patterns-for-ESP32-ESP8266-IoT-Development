# 19_mqtt_device_control/main.py

import network
import time
from machine import Pin
from umqtt.simple import MQTTClient

led = Pin(2, Pin.OUT)

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

BROKER = "broker.hivemq.com"
TOPIC = b"esp/control"


def callback(topic, msg):

    if msg == b"on":
        led.value(1)

    if msg == b"off":
        led.value(0)

    print("Command:", msg)


wifi = network.WLAN(network.STA_IF)
wifi.active(True)

if not wifi.isconnected():
    wifi.connect(SSID, PASSWORD)
    while not wifi.isconnected():
        time.sleep(1)

client = MQTTClient("esp_controller", BROKER)

client.set_callback(callback)
client.connect()
client.subscribe(TOPIC)

print("Waiting for commands")

while True:
    client.check_msg()