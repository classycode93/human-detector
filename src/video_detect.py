
import cv2
import imutils
from src.detector import detect

def detect_by_video(path, hog):
    video = cv2.VideoCapture(path)

    while video.isOpened():
        check, frame = video.read()
        if not check:
            break

        frame = imutils.resize(frame, width=min(800,frame.shape[1]))
        frame = detect(frame, hog)

        cv2.imshow("Human Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video.release()
    cv2.destroyAllWindows()
