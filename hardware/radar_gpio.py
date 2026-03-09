import RPi.GPIO as GPIO
import time
import atexit

RADAR_PIN = 23

GPIO.setmode(GPIO.BCM)
GPIO.setup(RADAR_PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)


def wait_for_motion():

    while True:

        if GPIO.input(RADAR_PIN) == 1:

            time.sleep(0.2)  # debounce delay
            return True

        time.sleep(0.05)


def cleanup():

    GPIO.cleanup()


atexit.register(cleanup)