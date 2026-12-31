import cv2

cap = cv2.VideoCapture('output.avi')
opened = cap.isOpened()

fourcc = cv2.VideoWriter_fourcc(*"MJPG")

height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
fps = cap.get(cv2.CAP_PROP_FPS)
frames = cap.get(cv2.CAP_PROP_FRAME_COUNT)

out = cv2.VideoWriter("reversed2.avi", fourcc, fps, (int(width), int(height)))

frame_index = frames-1

if(opened):
    while(frame_index!=0):
        #set pointer to last frame
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_index)
        ret, frame = cap.read()
        if (ret==True):
            cv2.imshow("Video Reversed", frame)
            out.write(frame)
            frame_index-=1
            if (cv2.waitKey(25)==27):
                break
        else:
            break

out.release()
cap.release()
cv2.destroyAllWindows()