# 23_data_logging_flash/main.py

import time
import random

log_file = "sensor_log.txt"

while True:

    value = random.randint(20, 35)

    with open(log_file, "a") as file:
        file.write("Temperature: {}\n".format(value))

    print("Logged:", value)

    time.sleep(5)