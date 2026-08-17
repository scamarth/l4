import cv2
import numpy as np

img = cv2.imread("eye.jpg")
co_g = img.copy()
grey = cv2.cvtColor(co_g,cv2.COLOR_BGR2GRAY)

#REDUCING NOISE
grey = cv2.medianBlur(grey,5)

#detectingcircles
circle = cv2.HoughCircles(
    grey,
    cv2.HOUGH_GRADIENT,
    dp = 1,
    minDist= 100,
    param1 = 100,
    param2 = 40,
    minRadius=30,
    maxRadius=60,
)
if circle is not None:
    circle = np.uint16(np.around(circle))
    x,y,r = circle[0][0]
    cv2.circle(co_g,(x,y),r,(124,56,234),2)
    cv2.circle(co_g,(x,y),2,(124,56,234),2)
cv2.imshow("rgerg",co_g)
cv2.waitKey(0)
cv2.destroyAllWindows()