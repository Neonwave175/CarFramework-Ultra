import cv2
import time

import send

TARGET_FPS = 24.0
FRAME_PERIOD = 1.0 / TARGET_FPS

cap = cv2.VideoCapture(0)
try:
    ret, old_frame = cap.read()
    while True:
        t = time.perf_counter()
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break

finally:
    cap.release()
