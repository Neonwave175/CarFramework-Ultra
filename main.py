import cv2

cap = cv2.VideoCapture(0)
try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break
        ok, buf = cv2.imencode('.avif', frame, [cv2.IMWRITE_AVIF_QUALITY, 50])
        print(frame.nbytes, len(buf))
finally:
    cap.release()
