import RPi.GPIO as GPIO
import time

GREEN_LED = 17
RED_LED = 27

GPIO.setmode(GPIO.BCM)
GPIO.setup(GREEN_LED, GPIO.OUT)
GPIO.setup(RED_LED, GPIO.OUT)

print("=== LED TEST STARTED ===")

try:

    print("Green LED ON")
    GPIO.output(GREEN_LED, True)
    time.sleep(3)

    print("Red LED ON")
    GPIO.output(GREEN_LED, False)
    GPIO.output(RED_LED, True)
    time.sleep(3)

    print("Turning both LEDs OFF")
    GPIO.output(GREEN_LED, False)
    GPIO.output(RED_LED, False)

    print("LED TEST COMPLETE")

finally:
    GPIO.cleanup()