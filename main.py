import cv2
import time
import asyncio
import send

TARGET_FPS = 24.0
FRAME_PERIOD = 1.0 / TARGET_FPS

cap = cv2.VideoCapture(0)
def main():
    try:
        ret, old_frame = cap.read()
        while True:
            t = time.perf_counter()
            ret, frame = cap.read()
            if not ret:
                print("Failed to grab frame")
                break
            old_frame = send.send(frame, old_frame)
            work_time = time.perf_counter() - t
            sleep_time = FRAME_PERIOD - work_time
            if sleep_time > 0:
                time.sleep(sleep_time)
    finally:
        cap.release()

main()
