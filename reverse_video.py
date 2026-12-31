import cv2

cap = cv2.VideoCapture('output.avi')
opened = cap.isOpened()

fourcc = cv2.VideoWriter_fourcc(*"MJPG")

height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
fps = cap.get(cv2.CAP_PROP_FPS)

out = cv2.VideoWriter("reversed.avi", fourcc, fps, (int(width), int(height)))

reverse_frames = list()

if(opened):
    while(opened):
        ret, frame = cap.read()
        if (ret==True):
            cv2.imshow("Video frame", frame)
            reverse_frames.append(frame)
            if (cv2.waitKey(25)==27):
                break
        else:
            break

reverse_frames[::] = reverse_frames[::-1]

for item in reverse_frames:
    out.write(item)

out.release()
cap.release()
cv2.destroyAllWindows()