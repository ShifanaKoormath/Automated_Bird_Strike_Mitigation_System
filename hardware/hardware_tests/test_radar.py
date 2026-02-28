import RPi.GPIO as GPIO
import time

RADAR_PIN = 23

GPIO.setmode(GPIO.BCM)
GPIO.setup(RADAR_PIN, GPIO.IN)

print("=== RADAR SENSOR TEST ===")
print("GPIO Pin:", RADAR_PIN)
print("Waiting for motion...")
print("Move your hand in front of the radar\n")

try:
    while True:

        value = GPIO.input(RADAR_PIN)

        if value == 1:
            print("MOTION DETECTED  | GPIO STATE:", value)
        else:
            print("NO MOTION        | GPIO STATE:", value)

        time.sleep(1)

except KeyboardInterrupt:
    GPIO.cleanup()