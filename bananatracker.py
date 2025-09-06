import cv2 as cv
from PIL import Image

from utils import get_limits

yellow = [0, 255, 255] # Yellow in BGR colorspace
cap = cv.VideoCapture(0)

while True:
    # Capture the frame from webcam.
    ret, frame = cap.read()
    # Convert the pixels in the frame to HSV color data.
    hsvImage = cv.cvtColor(frame, cv.COLOR_BGR2HSV)

    lowerLimit, upperLimit = get_limits(color=yellow)
    # Creates a boolean 2D RGB array of all pixels in HSV range.
    mask = cv.inRange(hsvImage, lowerLimit, upperLimit)

    # Convert this mask information to a form that Pillow can use.
    mask_ = Image.fromarray(mask)

    # Gets the bounding box of the mask.
    bbox = mask_.getbbox()

    if bbox is not None:
        x1, y1, x2, y2 = bbox

        frame = cv.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 5)

    cv.imshow("what da sigma", frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()

cv.destroyAllWindows()