import socket
import cv2
import numpy as np

LISTEN_HOST = "0.0.0.0"
LISTEN_PORT = 5005
WINDOW_NAME = "AVIF Diff Stream"


def main() -> None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((LISTEN_HOST, LISTEN_PORT))
    sock.settimeout(1.0)

    print(f"Listening for UDP AVIF diff stream on {LISTEN_HOST}:{LISTEN_PORT}...")

    try:
        while True:
            try:
                data, addr = sock.recvfrom(65535)
            except TimeoutError:
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
                continue

            arr = np.frombuffer(data, dtype=np.uint8)
            diff = cv2.imdecode(arr, cv2.IMREAD_COLOR)
            if diff is None:
                print(f"Dropped/corrupt packet ({len(data)} bytes) from {addr[0]}")
                continue

            cv2.imshow(WINDOW_NAME, diff)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        sock.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
