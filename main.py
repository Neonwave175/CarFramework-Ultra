import socket
import time
import cv2
import send

TARGET_FPS = 24.0
FRAME_PERIOD = 1.0 / TARGET_FPS
DEST = (input("Enter Mac IP: "), 5005)


def main():
    cap = cv2.VideoCapture(0)
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        ret, old_frame = cap.read()
        if not ret:
            print("Failed to grab initial frame")
            return

        while True:
            t = time.perf_counter()
            ret, frame = cap.read()
            if not ret:
                print("Failed to grab frame")
                break

            old_frame = send.send(frame, old_frame, sock, DEST)

            work_time = time.perf_counter() - t
            sleep_time = FRAME_PERIOD - work_time
            if sleep_time > 0:
                time.sleep(sleep_time)
    finally:
        sock.close()
        cap.release()


if __name__ == "__main__":
    main()
