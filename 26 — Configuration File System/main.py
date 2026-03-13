# 26_config_file_system/main.py

import json

CONFIG_FILE = "config.json"

default_config = {
    "device_name": "esp_device",
    "sample_rate": 10,
    "mode": "normal"
}

try:
    with open(CONFIG_FILE) as f:
        config = json.load(f)
        print("Loaded configuration")

except:
    config = default_config
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f)
    print("Created default configuration")

print(config)