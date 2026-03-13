# 27_boot_config_loader/main.py

import json

CONFIG_FILE = "config.json"

def load_config():
    with open(CONFIG_FILE) as f:
        return json.load(f)

config = load_config()

print("Device Name:", config["device_name"])
print("Sample Rate:", config["sample_rate"])
print("Mode:", config["mode"])