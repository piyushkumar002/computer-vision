import cv2

img = cv2.imread("test.jpeg")
# img = cv2.imread("test1.jpg")
# img = cv2.imread("test2.webp")
# img = cv2.imread("test4.jpg")

#Resize image
# img = cv2.resize(img, None, fx=0.1, fy=0.1) # For test4
# img = cv2.resize(img, None, fx=0.6, fy=0.6) # for test 1,2
img = cv2.resize(img, None, fx=0.5, fy=0.5) # for test

#Clear impurities
med_blur = cv2.medianBlur(img, 3)
med_blur = cv2.medianBlur(med_blur, 3)
med_blur = cv2.medianBlur(med_blur, 3)
# med_blur = cv2.medianBlur(med_blur, 3)
# med_blur = cv2.medianBlur(med_blur, 3)

med_blur = cv2.edgePreservingFilter(med_blur, sigma_s=20)

#Filtering
for i in range(3):
    filtered_img = cv2.bilateralFilter(med_blur, 3, 5, 5)
for i in range(3):
    filtered_img = cv2.bilateralFilter(med_blur, 5, 7, 7)

#Tuning - sharpening
gaus_blur = cv2.GaussianBlur(img, (3,3), 0)
sharpened = cv2.addWeighted(filtered_img, 1.2, gaus_blur, -0.2, 5)


cv2.imshow("Original image", img)
# cv2.imshow("Filtered image", filtered_img)
cv2.imshow("Water Art image", sharpened)

cv2.waitKey()