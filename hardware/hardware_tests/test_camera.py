import os

print("=== CAMERA TEST STARTED ===")

result = os.system("libcamera-still -o test_image.jpg --width 640 --height 480 -n")

if result == 0:
    print("Camera capture successful")
    print("Image saved as test_image.jpg")
else:
    print("Camera capture failed")

print("=== CAMERA TEST COMPLETE ===")