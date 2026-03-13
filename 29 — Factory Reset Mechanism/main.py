# 29_factory_reset/main.py

import os

CONFIG_FILE = "config.json"

def factory_reset():

    try:
        os.remove(CONFIG_FILE)
        print("Configuration removed")

    except:
        print("No configuration file found")

    print("Device reset complete")


factory_reset()