import RPi.GPIO as GPIO
import os
import atexit

GREEN_LED = 17
RED_LED = 27
SOUND_FILE = "deterrent.wav"

GPIO.setmode(GPIO.BCM)

GPIO.setup(GREEN_LED, GPIO.OUT)
GPIO.setup(RED_LED, GPIO.OUT)

# Ensure LEDs start OFF
GPIO.output(GREEN_LED, False)
GPIO.output(RED_LED, False)


def system_active():
    GPIO.output(GREEN_LED, True)
    GPIO.output(RED_LED, False)


def bird_detected():
    GPIO.output(GREEN_LED, False)
    GPIO.output(RED_LED, True)


def play_sound():
    if os.path.exists(SOUND_FILE):
        os.system(f"aplay {SOUND_FILE} &")   # run in background


def cleanup():
    GPIO.cleanup()


atexit.register(cleanup)