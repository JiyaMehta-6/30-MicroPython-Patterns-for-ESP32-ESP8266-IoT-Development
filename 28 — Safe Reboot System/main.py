# 28_safe_reboot/main.py

import machine
import time

print("System running...")

time.sleep(10)

print("Rebooting device")

machine.reset()