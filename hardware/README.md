

# Hardware Setup Guide

## Automated Bird Strike Mitigation System

This guide explains how to connect and run the hardware components used in the **Automated Bird Strike Mitigation System**.

The hardware setup allows the system to detect motion near airport runways and automatically activate deterrent mechanisms when a bird is detected.

---

# Hardware Components

The following hardware components are required:

* Raspberry Pi 3 Model B
* Raspberry Pi Camera Module
* mmWave Radar Motion Sensor
* PAM8403 Audio Amplifier
* 3W 4Ω Speaker
* Green LED (System Status)
* Red LED (Bird Detection Alert)
* Breadboard and jumper wires
* 220Ω resistors
* 5V / 3A power adapter

---

# System Workflow

The hardware system operates in the following sequence:

```
Radar detects motion
        ↓
Camera captures image
        ↓
ML model detects bird
        ↓
Red LED turns ON
        ↓
Deterrent sound is played
        ↓
Event is logged in dashboard
```

---

# Raspberry Pi Setup

Install Raspberry Pi OS using **Raspberry Pi Imager**.

After booting the system, update the packages:

```bash
sudo apt update
sudo apt upgrade -y
```

Install required Python packages:

```bash
pip3 install flask opencv-python numpy ultralytics pillow RPi.GPIO
```

---

# Enable Required Interfaces

Run:

```bash
sudo raspi-config
```

Navigate to:

```
Interface Options
```

Enable:

```
Camera
Serial Port
```

Reboot the system:

```bash
sudo reboot
```

---

# Hardware Wiring

## Radar Sensor

| Radar Pin | Raspberry Pi Pin |
| --------- | ---------------- |
| 3V3       | Pin 1            |
| GND       | Pin 6            |
| OT2       | GPIO23 (Pin 16)  |

---

## LEDs

| LED       | GPIO   |
| --------- | ------ |
| Green LED | GPIO17 |
| Red LED   | GPIO27 |

Each LED must use a **220Ω resistor**.

---

## Camera

Connect the **Raspberry Pi Camera ribbon cable** to the **CSI port**.

Important:

The **metal contacts should face the HDMI port**.

---

## Speaker and Amplifier

Connections:

```
Raspberry Pi Audio Jack → PAM8403 Amplifier Input
Amplifier Output → Speaker
Amplifier VCC → 5V
Amplifier GND → GND
```

---

# Running the Hardware Mode

Edit the configuration file:

```
config.py
```

Change:

```
MODE = "SIMULATION"
```

to

```
MODE = "HARDWARE"
```

---

# Start the System

Run the application:

```bash
python3 app.py
```

The system will start the web dashboard.

Open in a browser:

```
http://<raspberry_pi_ip>:5000
```

---

# System Behaviour

When the system is running:

* Green LED indicates monitoring mode
* Radar sensor detects motion
* Camera captures an image
* AI model checks for bird presence

If a bird is detected:

* Red LED turns ON
* Deterrent sound plays
* Event is recorded in the dashboard

---

# Testing Hardware Before Running

Before running the main system, verify hardware using the test scripts:

```
test_camera.py
test_radar.py
test_leds.py
test_sound.py
```

These scripts ensure that all hardware components function correctly.

---

# Troubleshooting

### Camera not working

Check:

* Camera cable orientation
* Camera enabled in `raspi-config`

---

### Radar not detecting motion

Verify:

* OT2 pin connected to GPIO23
* Radar power connections

---

### LEDs not lighting

Check:

* Correct GPIO pins
* Resistor placement

---

### No sound from speaker

Check:

* Amplifier power
* Speaker wiring
* Audio jack connection

---

# Important Notes

* Always test hardware before running the full system.
* Incorrect wiring may damage the Raspberry Pi.
* Ensure stable power supply (5V / 3A).

---
