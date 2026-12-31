import cv2
import numpy as np

img = cv2.imread("test.jpeg")

h = img.shape[1]
w = img.shape[0]

#rotation matrix
M = cv2.getRotationMatrix2D((h/2, w/2), -45, 1)

trans_img = cv2.warpAffine(img, M, (h, w))

cv2.imshow("Translated image", trans_img)

cv2.waitKey()