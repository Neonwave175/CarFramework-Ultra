import cv2

cap = cv2.VideoCapture(1)
try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break
        ok, buf = cv2.imencode('.avif', frame)
        print(frame.nbytes, len(buf))
finally:
    cap.release()
