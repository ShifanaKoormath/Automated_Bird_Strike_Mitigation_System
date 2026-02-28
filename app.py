from flask import Flask, render_template, request, redirect, url_for
import threading
import time
import csv
from datetime import datetime
import os

from config import COOLDOWN, MODE
from detector import detect_bird


# ================= MODE BASED IMPORTS =================

if MODE == "SIMULATION":

    from simulation.camera_sim import camera_stream
    from simulation.actuator_sim import deterrent_on, deterrent_off

else:

    from hardware.camera_pi import capture_image
    from hardware.actuator_gpio import deterrent_on, deterrent_off
    from hardware.radar_gpio import wait_for_motion


app = Flask(__name__)

# ================= SYSTEM STATE =================

status = "RUNNING"
motion_status = "NO"
bird_status = "NO"
detection_count = 0
last_detection = "None"
cooldown_active = False
lock = threading.Lock()

LOG_FILE = "logs/logs.csv"


# ================= LOGGING =================

def log_event(event):

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            event
        ])


def get_logs():

    try:

        with open(LOG_FILE, "r") as f:

            return list(csv.reader(f))[-10:]

    except:

        return []


# ================= DETECTION PIPELINE =================

def run_detection(trigger_type="AUTO"):

    global motion_status, bird_status, detection_count, last_detection, cooldown_active

    with lock:

        if cooldown_active:
            return

        cooldown_active = True

    motion_status = "YES"

    log_event(f"Scan Triggered ({trigger_type})")

    # ================= CAMERA CAPTURE =================

    if MODE == "SIMULATION":

        success = camera_stream.capture_image("static/last.jpg")

    else:

        success = capture_image("static/last.jpg")

    if not success:

        log_event("Camera Capture Failed")

        motion_status = "NO"
        cooldown_active = False

        return

    # ================= BIRD DETECTION =================

    detected = False

    for _ in range(3):

        if detect_bird("static/last.jpg"):

            detected = True
            break


    if detected:

        bird_status = "YES"

        detection_count += 1

        last_detection = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log_event("Bird Detected - Deterrent Activated")

        deterrent_on()

        time.sleep(COOLDOWN)

        deterrent_off()

    else:

        bird_status = "NO"

        log_event("No Bird Detected")

    motion_status = "NO"

    with lock:

        cooldown_active = False


# ================= HARDWARE RADAR LOOP =================

def radar_loop():

    while True:

        wait_for_motion()

        run_detection("RADAR")

        time.sleep(1)


# ================= DASHBOARD ROUTES =================

@app.route("/")
def index():

    logs = get_logs()

    return render_template(
        "index.html",
        status=status,
        motion=motion_status,
        bird=bird_status,
        count=detection_count,
        last=last_detection,
        logs=logs
    )


# Manual trigger (simulation only)

@app.route("/trigger", methods=["POST"])
def manual_trigger():

    if MODE == "SIMULATION":

        threading.Thread(
            target=run_detection,
            args=("MANUAL",),
            daemon=True
        ).start()

    return redirect(url_for("index"))


# ================= START SYSTEM =================

if __name__ == "__main__":

    os.makedirs("logs", exist_ok=True)
    os.makedirs("static", exist_ok=True)

    print(f"System Running in {MODE} mode...")

    # Start radar thread only in hardware mode
    if MODE == "HARDWARE":

        radar_thread = threading.Thread(
            target=radar_loop,
            daemon=True
        )

        radar_thread.start()

    app.run(host="0.0.0.0", port=5000)