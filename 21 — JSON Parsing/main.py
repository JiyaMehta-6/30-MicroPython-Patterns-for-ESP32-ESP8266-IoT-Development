# 21_json_parsing/main.py

import json

json_data = '''
{
    "device": "esp32",
    "temperature": 26,
    "humidity": 60
}
'''

data = json.loads(json_data)

print("Device:", data["device"])
print("Temperature:", data["temperature"])
print("Humidity:", data["humidity"])