import cv2

image1 = cv2.imread("test.jpeg", cv2.IMREAD_COLOR)

image2 = cv2.imread("test.jpeg", cv2.IMREAD_GRAYSCALE)

image3 = cv2.imread("test.jpeg", cv2.IMREAD_UNCHANGED)

cv2.imshow("sample iamge 1", image1)
cv2.imshow("sample iamge 2", image2)
cv2.imshow("sample iamge 3", image3)

# takes ms as arg but if nothing given
# then waits for user input/any key press
cv2.waitKey()