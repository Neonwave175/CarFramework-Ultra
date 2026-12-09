import cv2


def send(frame, old_frame, sock, dest):
    diff = cv2.absdiff(frame, old_frame)
    ok, buf = cv2.imencode(".avif", diff, [cv2.IMWRITE_AVIF_QUALITY, 50])
    if not ok or buf is None:
        print("Failed to encode frame")
        return old_frame

    payload = buf.tobytes()
    print(frame.nbytes, len(payload))
    sock.sendto(payload, dest)
    return frame
