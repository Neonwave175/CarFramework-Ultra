import cv2

def send(frame, old_frame):
    diff = cv2.absdiff(frame, old_frame)
    ok, buf = cv2.imencode('.avif', diff, [cv2.IMWRITE_AVIF_QUALITY, 50])
    print(frame.nbytes, len(buf))
    return old_frame
