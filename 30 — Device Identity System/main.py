# 30_device_identity/main.py

import machine
import ubinascii

chip_id = ubinascii.hexlify(machine.unique_id()).decode()

device_id = "esp_" + chip_id

print("Device ID:", device_id)