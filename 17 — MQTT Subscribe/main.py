# 17_mqtt_subscribe/main.py

import network
import time
from umqtt.simple import MQTTClient

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

MQTT_BROKER = "broker.hivemq.com"
CLIENT_ID = "esp_subscriber"
TOPIC = b"esp/commands"


def callback(topic, msg):
    print("Received message:")
    print(topic, msg)


wifi = network.WLAN(network.STA_IF)
wifi.active(True)

if not wifi.isconnected():
    wifi.connect(SSID, PASSWORD)
    while not wifi.isconnected():
        time.sleep(1)

client = MQTTClient(CLIENT_ID, MQTT_BROKER)

client.set_callback(callback)
client.connect()
client.subscribe(TOPIC)

print("Subscribed to topic")

while True:
    client.check_msg()