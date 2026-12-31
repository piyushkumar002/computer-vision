import cv2

cap = cv2.VideoCapture(0)
opened = cap.isOpened()

#fourcc - codec
fourcc = cv2.VideoWriter_fourcc(*'MJPG')

height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
fps = cap.get(cv2.CAP_PROP_FPS)

#video writer
out = cv2.VideoWriter("output.avi", fourcc, fps, (int(width), int(height)))

print(height, width)
print("Frames of video are {}".format(fps))

if(opened):
    while(cap.isOpened()):
        ret, frame = cap.read()
        if(ret == True):
            cv2.imshow("video window", frame)
            out.write(frame)
            if(cv2.waitKey(2)==27):
                break


# ret is a boolean to know if we got the frame or not.

# check every 2 ms if 27 or esc key is pressed

out.release()
cap.release()
cv2.destroyAllWindows()