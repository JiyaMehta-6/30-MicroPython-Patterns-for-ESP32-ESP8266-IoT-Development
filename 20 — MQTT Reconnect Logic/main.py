# 20_mqtt_reconnect/main.py

import network
import time
from umqtt.simple import MQTTClient

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

BROKER = "broker.hivemq.com"
TOPIC = b"esp/status"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

if not wifi.isconnected():
    wifi.connect(SSID, PASSWORD)
    while not wifi.isconnected():
        time.sleep(1)


def connect_mqtt():
    client = MQTTClient("esp_device", BROKER)
    client.connect()
    return client


client = connect_mqtt()

while True:

    try:
        client.publish(TOPIC, b"device_alive")
        print("Status sent")

    except:
        print("MQTT connection lost. Reconnecting...")
        client = connect_mqtt()

    time.sleep(10)