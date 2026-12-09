import struct
import socket
import cv2
import numpy as np

LISTEN_HOST = "0.0.0.0"
LISTEN_PORT = 5005
WINDOW_NAME = "Reconstructed Stream"
HEADER_FMT = "!BI"
HEADER_SIZE = struct.calcsize(HEADER_FMT)


def main() -> None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((LISTEN_HOST, LISTEN_PORT))
    sock.settimeout(1.0)

    reconstructed: np.ndarray | None = None
    last_frame_id: int | None = None

    print(f"Listening for UDP AVIF stream on {LISTEN_HOST}:{LISTEN_PORT}...")

    try:
        while True:
            try:
                data, addr = sock.recvfrom(65535)
            except TimeoutError:
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
                continue

            if len(data) <= HEADER_SIZE:
                continue

            msg_type, frame_id = struct.unpack(HEADER_FMT, data[:HEADER_SIZE])
            encoded = np.frombuffer(data[HEADER_SIZE:], dtype=np.uint8)
            decoded = cv2.imdecode(encoded, cv2.IMREAD_COLOR)
            if decoded is None:
                print(f"Dropped/corrupt frame {frame_id} from {addr[0]}")
                continue

            if msg_type == 0:
                # Keyframe resets state cleanly
                reconstructed = decoded
                last_frame_id = frame_id
            elif msg_type == 1:
                # Skip diff if a prior packet was dropped or no keyframe exists yet
                if reconstructed is None or last_frame_id is None or frame_id != last_frame_id + 1:
                    reconstructed = None
                    last_frame_id = None
                    continue

                delta = decoded.astype(np.int16) - 128
                # Ignore tiny AVIF noise (+/- 2 levels around neutral 128)
                delta[np.abs(delta) <= 2] = 0
                reconstructed = np.clip(reconstructed.astype(np.int16) + delta, 0, 255).astype(np.uint8)
                last_frame_id = frame_id


                delta = decoded.astype(np.int16) - 128
                reconstructed = np.clip(reconstructed.astype(np.int16) + delta, 0, 255).astype(np.uint8)
                last_frame_id = frame_id

            if reconstructed is not None:
                cv2.imshow(WINDOW_NAME, reconstructed)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        sock.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
