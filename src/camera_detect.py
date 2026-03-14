
import cv2
from src.detector import detect

def detect_by_camera(hog):
    video = cv2.VideoCapture(0)

    while True:
        check, frame = video.read()
        if not check:
            break

        frame = detect(frame, hog)
        cv2.imshow("Human Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video.release()
    cv2.destroyAllWindows()
