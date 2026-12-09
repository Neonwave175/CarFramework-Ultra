import struct
import cv2
import numpy as np

# Header: magic (1B: 0=keyframe, 1=biased-diff) + frame_id (uint32)
HEADER_FMT = "!BI"
KEYFRAME_INTERVAL = 30


def make_send_fn(quality: int = 50, keyframe_interval: int = KEYFRAME_INTERVAL):
    frame_idx = 0

    def send(frame: np.ndarray, old_frame: np.ndarray, sock, dest) -> np.ndarray:
        nonlocal frame_idx
        is_diff = (frame_idx % keyframe_interval) != 0 and old_frame is not None

        if is_diff:
            # Shift signed diff (-255..+255) into [0..255] centered at 128
            signed_diff = frame.astype(np.int16) - old_frame.astype(np.int16) + 128
            to_encode = np.clip(signed_diff, 0, 255).astype(np.uint8)
            msg_type = 1
        else:
            to_encode = frame
            msg_type = 0

        ok, buf = cv2.imencode(".avif", to_encode, [cv2.IMWRITE_AVIF_QUALITY, quality])
        if not ok or buf is None:
            print("Failed to encode frame")
            return old_frame

        header = struct.pack(HEADER_FMT, msg_type, frame_idx)
        payload = header + buf.tobytes()
        print(f"frame={frame_idx} type={'diff' if is_diff else 'key'} raw={frame.nbytes} pkt={len(payload)}")
        sock.sendto(payload, dest)

        frame_idx += 1
        return frame

    return send


# Default callable matching `send.send(frame, old_frame, sock, dest)`
send = make_send_fn()
