import cv2

img = cv2.imread("test.jpeg")
img = cv2.resize(img, None, fx=0.4, fy=0.4, interpolation=cv2.INTER_CUBIC)

#gaussian blur for sharpening
blurred = cv2.GaussianBlur(img, (5,5), 0) #source, kernel, standard_deviation

#both weights must add to 1 so brightness doesn't get affected
# gamma value (last parameter) = 0 means no value is added to each pixel after combination
sharp = cv2.addWeighted(img, 2.5, blurred, -1.5, 0) 

cv2.imshow("Original image", img)
cv2.imshow("sharpened image", sharp)

cv2.waitKey()

