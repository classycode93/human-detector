
import cv2
import imutils
from src.detector import detect

def detect_by_image(path, hog):
    image = cv2.imread(path)
    image = imutils.resize(image, width=min(800,image.shape[1]))

    result = detect(image, hog)

    cv2.imshow("Human Detection", result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
