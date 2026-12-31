import cv2

# instance of camera 
# 1. can read videos through name as argument
# 2. can read cameras through index 0, 1, 2, etc.
# 3. can read camera through IP

cap = cv2.VideoCapture(0)

opened = cap.isOpened()

height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
fps = cap.get(cv2.CAP_PROP_FPS)

print(height, width)
print("Frames of video are {}".format(fps))

if(opened):
    while(cap.isOpened()):
        ret, frame = cap.read()
        if(ret == True):
            cv2.imshow("video window", frame)
            if(cv2.waitKey(2)==27):
                break


# ret is a boolean to know if we got the frame or not.

# check every 2 ms if 27 or esc key is pressed

cap.release()
cv2.destroyAllWindows()