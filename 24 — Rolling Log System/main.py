# 24_rolling_log/main.py

import os
import time

LOG_FILE = "device.log"
MAX_SIZE = 2000   # bytes

def write_log(message):

    try:
        size = os.stat(LOG_FILE)[6]
    except:
        size = 0

    if size > MAX_SIZE:
        print("Log file reset")
        open(LOG_FILE, "w").close()

    with open(LOG_FILE, "a") as f:
        f.write(message + "\n")


while True:

    write_log("Device heartbeat")

    print("Log entry added")

    time.sleep(5)