

# Automated Bird Strike Mitigation System

## Hardware Verification Test Scripts

This repository contains **hardware test scripts** for the *Automated Bird Strike Mitigation System*.

Before running the full project, students **must verify that all hardware components are working correctly** using these scripts.

These tests help confirm that:

* Raspberry Pi camera is working
* Radar motion sensor detects movement
* LEDs respond to GPIO signals
* Speaker and amplifier output sound

Running these tests first prevents hardware-related issues during the final demonstration.

---

# Hardware Components Required

The following components should already be connected to the Raspberry Pi:

* Raspberry Pi 3 Model B
* Raspberry Pi Camera Module
* mmWave Radar Motion Sensor
* Green LED (System Active)
* Red LED (Bird Detection)
* PAM8403 Audio Amplifier
* 3W Speaker
* Breadboard and jumper wires
* 220Ω resistors for LEDs
* 5V / 3A power adapter

---

# 1. Install Raspberry Pi OS (if not already done)

Install Raspberry Pi OS on the microSD card.

Recommended tool:

* Raspberry Pi Imager

Steps:

1. Download Raspberry Pi Imager from
   [https://www.raspberrypi.com/software/](https://www.raspberrypi.com/software/)

2. Insert the microSD card into your computer.

3. Open Raspberry Pi Imager and select:

```
Operating System → Raspberry Pi OS (64-bit)
Storage → Your microSD card
```

4. Click **Write**.

5. Insert the SD card into the Raspberry Pi and power it on.

---

# 2. Connect Raspberry Pi to Internet

Connect the Raspberry Pi to the internet.

You can use either:

### WiFi

Use the WiFi icon in the top-right corner of the desktop.

### Ethernet

Connect a LAN cable directly to your router.

---

# 3. Update the Raspberry Pi System

Open a terminal and run:

```
sudo apt update
sudo apt upgrade -y
```

This ensures the system packages are up to date.

---

# 4. Install Required Python Libraries

Install the required libraries for the hardware tests.

```
pip3 install RPi.GPIO opencv-python
```

---

# 5. Enable Raspberry Pi Interfaces

Some hardware requires system interfaces to be enabled.

Run:

```
sudo raspi-config
```

Navigate to:

```
Interface Options
```

Enable the following:

```
Camera
Serial Port
```

After enabling them, reboot the system:

```
sudo reboot
```

---

# 6. Hardware Wiring Overview

Make sure the hardware is wired correctly.

### Radar Sensor

| Radar Pin | Raspberry Pi Pin |
| --------- | ---------------- |
| 3V3       | Pin 1 (3.3V)     |
| GND       | Pin 6 (Ground)   |
| OT2       | GPIO23 (Pin 16)  |

### LEDs

| LED       | GPIO Pin        |
| --------- | --------------- |
| Green LED | GPIO17 (Pin 11) |
| Red LED   | GPIO27 (Pin 13) |

Each LED should use a **220Ω resistor**.

### Camera

Connect the Raspberry Pi camera ribbon cable to the **CSI camera port**.

Important:
The **metal contacts should face the HDMI port**.

### Speaker and Amplifier

Connections:

```
Raspberry Pi Audio Jack → PAM8403 Amplifier Input
Amplifier Output → Speaker
Amplifier VCC → 5V
Amplifier GND → GND
```

---

# 7. Running the Hardware Tests

Navigate to the test folder:

```
cd hardware_tests
```

Run the tests **in the following order**.

---

# Test 1 — Camera Test

Run:

```
python3 test_camera.py
```

Expected result:

* Camera LED turns on briefly
* An image named `test_image.jpg` appears

If it fails:

* Check camera ribbon cable orientation
* Ensure camera is enabled in `raspi-config`

---

# Test 2 — Radar Motion Sensor

Run:

```
python3 test_radar.py
```

Expected terminal output:

```
No motion
No motion
Motion detected!
```

Move your hand in front of the radar to trigger motion.

If motion is never detected:

* Verify OT2 pin connection
* Check radar power connections

---

# Test 3 — LED Test

Run:

```
python3 test_leds.py
```

Expected behaviour:

1. Green LED turns ON
2. Red LED turns ON
3. Both LEDs turn OFF

If LEDs do not light:

* Check GPIO pin connections
* Verify resistor placement

---

# Test 4 — Sound Test

Run:

```
python3 test_sound.py
```

Expected result:

The speaker should play the deterrent sound.

If no sound is heard:

* Check amplifier power
* Verify speaker wiring
* Ensure audio output is enabled

---

# Important

Do **not proceed to the main project** until all tests pass.

If any test fails:

* Re-check the hardware wiring
* Verify power connections
* Ensure Raspberry Pi interfaces are enabled

---

# After All Tests Pass

Once all hardware components are verified, the full system project will be provided.

The full system will integrate:

* Radar motion detection
* Camera capture
* AI bird detection
* LED alerts
* Deterrent sound
* Web dashboard monitoring

---

# Quick Test Summary

Run these commands in order:

```
python3 test_camera.py
python3 test_radar.py
python3 test_leds.py
python3 test_sound.py
```

All tests must pass before running the main system.

---
