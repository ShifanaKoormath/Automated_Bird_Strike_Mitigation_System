import RPi.GPIO as GPIO
import os

GREEN_LED = 17
RED_LED = 27

GPIO.setmode(GPIO.BCM)

GPIO.setup(GREEN_LED, GPIO.OUT)
GPIO.setup(RED_LED, GPIO.OUT)

def system_active():
    GPIO.output(GREEN_LED, True)
    GPIO.output(RED_LED, False)

def bird_detected():
    GPIO.output(GREEN_LED, False)
    GPIO.output(RED_LED, True)

def play_sound():
    os.system("aplay deterrent.wav")