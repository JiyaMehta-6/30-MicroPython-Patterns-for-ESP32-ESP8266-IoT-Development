# 16_mqtt_publish/main.py

import network
import time
from umqtt.simple import MQTTClient

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

MQTT_BROKER = "broker.hivemq.com"
CLIENT_ID = "esp_device_01"
TOPIC = b"esp/test"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

if not wifi.isconnected():
    wifi.connect(SSID, PASSWORD)
    while not wifi.isconnected():
        time.sleep(1)

print("Connected to WiFi")

client = MQTTClient(CLIENT_ID, MQTT_BROKER)
client.connect()

print("Connected to MQTT")

client.publish(TOPIC, b"Hello from ESP")

print("Message published")

client.disconnect()