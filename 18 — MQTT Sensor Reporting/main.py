# 18_mqtt_sensor_reporting/main.py

import network
import time
import random
from umqtt.simple import MQTTClient

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

MQTT_BROKER = "broker.hivemq.com"
TOPIC = b"esp/sensor"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)

if not wifi.isconnected():
    wifi.connect(SSID, PASSWORD)
    while not wifi.isconnected():
        time.sleep(1)

client = MQTTClient("esp_sensor", MQTT_BROKER)
client.connect()

while True:

    value = random.randint(20, 35)

    client.publish(TOPIC, str(value))

    print("Published value:", value)

    time.sleep(10)