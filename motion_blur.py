import cv2
import numpy as np

img = cv2.imread("test.jpeg")

#defining kernel for motion blur
kernel = np.zeros((20,20), dtype="float32") 

kernel[2,:] = np.ones(20)/20


#convolution operation
blurred = cv2.filter2D(img, ddepth=-1, kernel=kernel)

cv2.imshow("Original image", img)
cv2.imshow("Motion Blurred image", blurred)

cv2.waitKey()
