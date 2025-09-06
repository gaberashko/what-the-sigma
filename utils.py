import numpy as np
import cv2 as cv



def get_limits(color):

    c = np.uint8([[color]]) # Insert the RGB values to convert to HSV
    hsvC = cv.cvtColor(c, cv.COLOR_BGR2HSV)

    lowerLimit = hsvC[0][0][0] - 10, 40, 50
    upperLimit = hsvC[0][0][0] + 15, 255, 255

    lowerLimit = np.array(lowerLimit, dtype=np.uint8)
    upperLimit = np.array(upperLimit, dtype=np.uint8)

    return lowerLimit, upperLimit

