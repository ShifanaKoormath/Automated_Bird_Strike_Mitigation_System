import cv2
import threading
import time
from config import CAMERA_INDEX

class CameraStream:
    def __init__(self):
        self.cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)
        self.frame = None
        self.running = True

        # warm up camera
        time.sleep(2)

        thread = threading.Thread(target=self.update, daemon=True)
        thread.start()

    def update(self):
        while self.running:
            ret, frame = self.cap.read()
            if ret:
                self.frame = frame
            time.sleep(0.03)  # ~30 FPS

    def capture_image(self, path="static/last.jpg"):
        if self.frame is not None:
            cv2.imwrite(path, self.frame)
            return True
        return False

# Create global camera stream
camera_stream = CameraStream()