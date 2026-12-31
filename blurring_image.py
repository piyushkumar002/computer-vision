import cv2
import numpy as np

img = cv2.imread("test.jpeg")

#defining kernel
kernel_5 = np.ones((5,5), dtype="float32") / 25
kernel_9 = np.ones((9,9), dtype="float32") / 81
# kernel_15 = np.ones(15) /

#convolution operation
blurred_9 = cv2.filter2D(img, ddepth=-1, kernel=kernel_9)

blurred_5 = cv2.filter2D(img, ddepth=-1, kernel=kernel_5)

cv2.imshow("Original image", img)
cv2.imshow("Blurred image 9 by 9", blurred_9)
cv2.imshow("Blurred image 5 by 5", blurred_5)

cv2.waitKey()
