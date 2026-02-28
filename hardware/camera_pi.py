import os

def capture_image(path="static/last.jpg"):

    cmd = f"libcamera-still --width 512 --height 384 -n"

    os.system(cmd)

    return path