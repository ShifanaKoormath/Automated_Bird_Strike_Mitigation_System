from ultralytics import YOLO
import cv2

# Load lightweight model (downloads automatically first run)
model = YOLO("yolov8n.pt")

BIRD_CLASS_ID = 14  # COCO dataset: bird = 14
CONF_THRESHOLD = 0.45

def detect_bird(image_path):
    img = cv2.imread(image_path)

    # Resize for faster inference
    img = cv2.resize(img, (416, 416))
    results = model(img, verbose=False)[0]

    detected = False

    for box in results.boxes:
        cls = int(box.cls[0])
        conf = float(box.conf[0])

        if cls == BIRD_CLASS_ID and conf > CONF_THRESHOLD:
            detected = True
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(img, f"Bird {conf:.2f}", (x1, y1-5),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)

    cv2.imwrite(image_path, img)
    return detected