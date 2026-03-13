# 25_sensor_data_buffer/main.py

import time
import random

buffer = []

BUFFER_LIMIT = 5


def send_data(data):
    print("Sending batch:", data)


while True:

    sensor_value = random.randint(20, 35)

    buffer.append(sensor_value)

    print("Collected:", sensor_value)

    if len(buffer) >= BUFFER_LIMIT:
        send_data(buffer)
        buffer = []

    time.sleep(2)