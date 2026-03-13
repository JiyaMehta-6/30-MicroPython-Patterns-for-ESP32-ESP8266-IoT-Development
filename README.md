# MicroPython ESP Projects

30 practical MicroPython patterns for building real ESP8266 / ESP32 IoT applications.

Most tutorials teach MicroPython using trivial examples like blinking LEDs.  
This repository focuses instead on **practical applications and reusable embedded concepts** used in real IoT systems.

Each example demonstrates:

• A real-world use case  
• A reusable programming pattern  
• A small, understandable codebase  

The goal is to help developers understand **how embedded applications are actually structured**, not just how to toggle pins.

---

# Supported Hardware

This repository focuses on:

- ESP8266
- ESP32

Most examples work on both boards with minimal changes.

---

# Repository Structure

Each example contains:

- `main.py` → working code
- `concept.txt` → explanation

---

# Example Categories

## Networking Fundamentals

1. Connect to WiFi
2. Automatic WiFi reconnect
3. Scan available networks
4. Device configuration via Access Point
5. Store WiFi credentials in flash

---

## HTTP Applications

6. Send HTTP GET request
7. Send HTTP POST data
8. Read JSON API
9. Simple REST client
10. Periodic cloud data upload

---

## Web Servers on ESP

11. Local web server
12. Control LED from browser
13. Web dashboard
14. Sensor data webpage
15. Web-based device configuration

---

## IoT Communication

16. MQTT publish
17. MQTT subscribe
18. MQTT sensor reporting
19. Device command control
20. MQTT reconnect logic

---

## Data Handling

21. JSON parsing
22. JSON device status report
23. Data logging to flash
24. Rolling log system
25. Sensor data buffering

---

## Device Management

26. Configuration file system
27. Boot configuration loader
28. Safe reboot system
29. Factory reset mechanism
30. Device status reporting

---

# Getting Started

## 1. Flash MicroPython Firmware

Download firmware:

https://micropython.org/download/

Flash using `esptool`:
esptool.py erase_flash
esptool.py write_flash -z 0x1000 firmware.bin


---

## 2. Upload Code

You can upload scripts using:

- Thonny
- mpremote
- ampy
- rshell

Example using mpremote: mpremote connect /dev/ttyUSB0 fs cp main.py :


---

# Goal of This Repository

This project aims to teach **practical embedded programming patterns**, including:

- network communication
- web interfaces
- cloud interaction
- device configuration
- data handling

Instead of isolated hardware demos, the examples focus on **building blocks used in real IoT systems**.

---

# License

MIT License



