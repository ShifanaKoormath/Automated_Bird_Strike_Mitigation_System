# Automated Bird Strike Mitigation System – Radar Standalone Mode

This branch implements a **standalone hardware prototype** where a **radar sensor detects motion and the system activates deterrents automatically**.
It removes camera and AI detection requirements so the system runs **reliably on Raspberry Pi hardware**.

The system demonstrates an **airport bird strike mitigation concept** using motion detection, deterrent activation, and a monitoring dashboard.

---

# System Architecture

Radar detects motion in the protected zone.

```
Radar Sensor
     ↓
Raspberry Pi
     ↓
Motion Detected
     ↓
Bird Assumed
     ↓
Activate Deterrent
     ↓
LED + Sound Alert
     ↓
Dashboard Log
```

This mode ensures the system functions **without camera or heavy AI models**, making it suitable for **embedded deployment and demonstration**.

---

# Features

* Radar based motion detection
* Automatic deterrent activation
* LED visual warning system
* Sound deterrent system
* Web dashboard monitoring
* Event logging
* Manual trigger for testing
* Fully standalone hardware operation

---

# Hardware Components

| Component              | Purpose                 |
| ---------------------- | ----------------------- |
| Raspberry Pi 5         | Main controller         |
| Microwave Radar Sensor | Motion detection        |
| Red LED                | Bird alert indicator    |
| Green LED              | System status indicator |
| PAM8403 Amplifier      | Audio driver            |
| Speaker                | Bird deterrent sound    |
| Resistors (220Ω)       | LED protection          |

---

# Hardware Wiring

## Radar Sensor

| Radar Pin | Raspberry Pi |
| --------- | ------------ |
| VCC       | 5V           |
| GND       | GND          |
| OUT       | GPIO23       |

---

## LEDs

| LED       | GPIO   |
| --------- | ------ |
| Green LED | GPIO17 |
| Red LED   | GPIO27 |

Each LED must use a **220Ω resistor**.

---

## Speaker

```
Raspberry Pi Audio Jack
        ↓
PAM8403 Amplifier
        ↓
Speaker
```

---

# Software Requirements

Install required Python packages:

```
pip3 install flask RPi.GPIO --break-system-packages
```

Ensure the deterrent sound file exists:

```
deterrent.wav
```

---

# Running the System

Navigate to the project directory:

```
cd Automated_Bird_Strike_Mitigation_System
```

Start the system:

```
python3 app.py
```

The server will start:

```
http://0.0.0.0:5000
```

---

# Access the Dashboard

Open a browser and visit:

```
http://<raspberry_pi_ip>:5000
```

Example:

```
http://192.168.1.10:5000
```

---

# System Operation

When radar detects motion:

1. Radar sensor triggers GPIO input
2. System logs motion detection
3. Bird presence is assumed
4. Red LED turns ON
5. Deterrent sound plays
6. Event appears on dashboard

Example log:

```
2026-03-09 19:12:03  Radar Motion Detected
2026-03-09 19:12:03  Bird Assumed - Deterrent Activated
```

---

# Dashboard Information

The dashboard displays:

| Field           | Description            |
| --------------- | ---------------------- |
| System Status   | Current system state   |
| Motion          | Motion detection state |
| Bird            | Bird presence state    |
| Detection Count | Total triggers         |
| Last Detection  | Last event timestamp   |
| Logs            | Recent system events   |

---

# Project Modes

The repository supports multiple development modes.

### Simulation Mode

AI detection using test images or webcam.

### Hardware Mode

Full system with camera and AI detection.

### Radar Standalone Mode

Motion-based deterrent activation without camera or AI.

This branch implements **Radar Standalone Mode**.

---

# Folder Structure

```
Automated_Bird_Strike_Mitigation_System
│
├── app.py
├── config.py
├── detector.py
├── deterrent.wav
│
├── hardware
│   ├── actuator_gpio.py
│   └── radar_gpio.py
│
├── simulation
│
├── templates
│
├── static
│
└── logs
```

---

# Demonstration Workflow

1. System boots on Raspberry Pi
2. Green LED indicates active system
3. Radar detects motion
4. Red LED activates
5. Sound deterrent plays
6. Dashboard logs the event

---

# Notes

* Radar sensor may trigger multiple times; a cooldown mechanism is implemented.
* Raspberry Pi 5 is recommended for stable operation.
* Camera and AI modules are optional and used in other branches.

---

# License

Educational project prototype for demonstration of wildlife hazard mitigation systems.
