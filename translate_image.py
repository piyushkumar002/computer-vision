import cv2
import numpy as np

img = cv2.imread("test.jpeg")

tx = 200
ty = 200

h = img.shape[1]
w = img.shape[0]

#translation matrix
t_mat = np.array([(1, 0, tx), (0, 1, ty)], dtype="float32")

trans_img = cv2.warpAffine(img, t_mat, (h, w))

cv2.imshow("Translated image", trans_img)

cv2.waitKey()