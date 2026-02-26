

# Automated Bird Strike Mitigation System (Prototype)

An intelligent, automated prototype designed to detect bird presence and activate a non-harmful deterrent mechanism. The system demonstrates how computer vision, embedded systems, and automation can help reduce wildlife hazards near airport runways.

> ⚠️ This is a **prototype / proof-of-concept**, not a full industrial airport deployment.

---

## Features

- Real-time bird detection using **Machine Learning (YOLOv8)**
- Manual trigger based detection (stable for demo)
- Continuous live camera monitoring
- Visual detection with **bounding box**
- Automated deterrent simulation (sound alert)
- Real-time monitoring dashboard
- Event logging with timestamps
- Cooldown mechanism to prevent repeated triggers
- Simulation mode (Laptop/Webcam)
- Hardware mode (Raspberry Pi) — *Coming Next*

---

## System Workflow

Manual Trigger → Capture Frame → ML Bird Detection →  
If Bird Detected → Sound Alert → Log Event → Update Dashboard

---

## Tech Stack

- Python
- OpenCV
- YOLOv8 (Ultralytics)
- Flask (Web Dashboard)
- NumPy
- Torch

---

## Project Structure

```

Automated_Bird_Strike_Mitigation_System/
│
├── app.py
├── detector.py
├── camera.py
├── config.py
├── actuator_sim.py
├── requirements.txt
├── bird_ref.jpg
├── deterrent.wav (optional)
│
├── logs/
│   └── logs.csv
│
├── static/
│   └── last.jpg
│
└── templates/
└── index.html

````

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/ShifanaKoormath/Automated_Bird_Strike_Mitigation_System.git
cd Automated_Bird_Strike_Mitigation_System
````

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Run the System

```bash
python app.py
```

Open browser:

```
http://127.0.0.1:5000
```

---

## How to Test

1. Start the system
2. Hold bird image in front of camera
3. Click **MANUAL TRIGGER**
4. System should:

   * Detect bird
   * Show bounding box
   * Play sound
   * Update counter
   * Log event
5. Remove bird → trigger again → no detection expected

---

## Dashboard Shows

* System Status
* Motion / Trigger State
* Bird Detection Status
* Detection Counter
* Last Detection Time
* Live Camera Frame
* Event Logs

---

## Limitations

* Prototype operates at short range
* Requires clear bird visibility
* Not optimized for harsh weather / outdoor environment
* ML model runs slower on low-power hardware (Raspberry Pi)

---

## Future Enhancements

* Raspberry Pi hardware integration
* Real radar motion sensing
* Automatic detection (no manual trigger)
* High-power acoustic deterrent
* Drone-based monitoring
* Detection analytics & prediction
* Cloud dashboard

---

## Author

**Shifana K**
Computer Science Engineering

---

## License

This project is for academic and research purposes only.

````
