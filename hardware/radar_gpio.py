import RPi.GPIO as GPIO
import time

RADAR_PIN = 23

GPIO.setmode(GPIO.BCM)
GPIO.setup(RADAR_PIN, GPIO.IN)

def wait_for_motion():

    while GPIO.input(RADAR_PIN) == 0:
        time.sleep(0.1)

    return True