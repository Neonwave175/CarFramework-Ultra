import cv2

cap = cv2.VideoCapture(0)
try:
    while not stop.is_set():
        ret, frame = await asyncio.to_thread(cap.read)
        if not ret:
            print("Failed to grab frame")
            break
        print(len(frame))
finally:
    cap.release()
