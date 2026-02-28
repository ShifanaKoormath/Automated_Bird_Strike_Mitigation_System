
---

# Automated Bird Strike Mitigation System

A prototype system designed to **detect birds near airport runways and automatically activate deterrent mechanisms** to reduce the risk of bird strikes during aircraft operations.

This project combines **computer vision, machine learning, and embedded hardware** to create a real-time bird monitoring and deterrence system.

---

# Project Overview

Bird strikes are a major safety concern in aviation. This system demonstrates how **AI-based detection and automated deterrence mechanisms** can help reduce wildlife hazards near airport runways.

The system works by:

```
Radar Motion Detection
        ↓
Camera Image Capture
        ↓
Machine Learning Bird Detection
        ↓
Deterrent Activation (LED + Sound)
        ↓
Event Logging & Dashboard Monitoring
```

The project supports **two operating modes**:

* **Simulation Mode** – runs entirely on a laptop for development and demonstration.
* **Hardware Mode** – integrates with Raspberry Pi and real sensors.

---

# Repository Branch Structure

This repository uses **two branches** for different stages of the project.

## `main` branch — Simulation Mode (Stable)

The `main` branch contains the **fully working simulation version** of the system.

Features:

* Laptop webcam image capture
* Machine learning bird detection
* Web dashboard monitoring
* Sound alert simulation
* No hardware required

This branch is the **safest version for testing and demonstration without hardware**.

---

## `hardware-mode` branch — Hardware Integration

The `hardware-mode` branch contains the **full Raspberry Pi hardware implementation**.

Additional features:

* Radar motion detection
* Raspberry Pi camera integration
* GPIO-controlled LEDs
* Speaker deterrent system
* Embedded deployment support

This branch also retains **simulation capability**, allowing fallback testing if hardware fails.

---

# Switching Between Branches

To use the simulation version:

```
git clone https://github.com/ShifanaKoormath/Automated_Bird_Strike_Mitigation_System.git
cd Automated_Bird_Strike_Mitigation_System
git checkout main
```

To use the hardware-enabled version:

```
git checkout hardware-mode
```

---

# Project Structure

```
Automated_Bird_Strike_Mitigation_System

hardware/
    README.md
    camera_pi.py
    radar_gpio.py
    actuator_gpio.py

simulation/
    README.md
    camera_sim.py
    radar_sim.py
    actuator_sim.py

templates/
    index.html

static/
    last.jpg

logs/
    logs.csv

app.py
config.py
detector.py
deterrent.wav
README.md
```

---

# Machine Learning Model

The project uses a pretrained object detection model from **Ultralytics YOLOv8**.

Model used:

```
YOLOv8 Nano (yolov8n.pt)
```

The model is trained using the **COCO Dataset 2017**, which includes labeled images for 80 object classes including birds.

The nano model was selected because it:

* Runs efficiently on embedded devices
* Supports real-time inference
* Maintains good detection accuracy

---

# Running the Project

## Simulation Mode

Recommended for development and testing.

```
git checkout main
python app.py
```

Open the dashboard:

```
http://localhost:5000
```

Detailed instructions are available in:

```
simulation/README.md
```

---

## Hardware Mode

Used for running the system on Raspberry Pi with sensors.

```
git checkout hardware-mode
python3 app.py
```

Access dashboard:

```
http://<raspberry_pi_ip>:5000
```

Detailed instructions are available in:

```
hardware/README.md
```

---

# Hardware Components

* Raspberry Pi 3 Model B
* Raspberry Pi Camera Module
* mmWave Radar Motion Sensor
* PAM8403 Audio Amplifier
* 3W Speaker
* Green LED (System Status)
* Red LED (Bird Detection Alert)
* Breadboard and jumper wires
* 220Ω resistors
* 5V / 3A power supply

---

# Hardware Testing

Before running hardware mode, verify all components using the hardware test scripts available in:

```
https://github.com/ShifanaKoormath/bird-strike-hardware-tests
```

These tests confirm:

* Camera functionality
* Radar motion detection
* LED GPIO control
* Speaker output

---

# Future Improvements

Possible enhancements include:

* Multi-camera monitoring system
* Edge AI optimization
* Drone-based bird deterrence
* Ultrasonic deterrent systems
* Cloud-based wildlife monitoring dashboard

---

# License

This project is developed for **educational and research purposes**.

---
