import cv2

image = cv2.imread("test.jpeg")
resize = (500, 500)
image_resized = cv2.resize(image, resize)
# image_resized = cv2.resize(image, None, fx=2, fy=1.5, interpolation=cv2.INTER_CUBIC)

img_resized_linear = cv2.resize(image, resize, interpolation=cv2.INTER_LINEAR)

img_resized_cubic = cv2.resize(image, resize, interpolation=cv2.INTER_CUBIC)

img_resized_area = cv2.resize(image, resize, interpolation=cv2.INTER_AREA)

cv2.imshow("Original image",image_resized)
cv2.imshow("Linear interpolation", img_resized_linear)
cv2.imshow("Cubic interpolation", img_resized_cubic)
cv2.imshow("Area interpolation", img_resized_area)

cv2.waitKey()
