from datetime import datetime
import cv2

print("팀넘버를 입력하십시오.")
teamnumber = input()

robot_ip = "10." + teamnumber[:2] + "." + teamnumber[2:] + ".2"
flip = False

taken = False

cam = cv2.VideoCapture(f"http://{robot_ip}:1181/stream.mjpg")
while True:
    
    ret, last_frame = cam.read()
    if not ret:
        cam = cv2.VideoCapture(f"http://{robot_ip}:1181/stream.mjpg")
        continue
    if flip:
        last_frame = cv2.flip(last_frame,-1)
    cv2.imshow('frame', last_frame)
    key = cv2.waitKey(1)
    if key & 0xFF == ord('s'):
        if taken: continue
        taken = True
        now = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename=f"{now}.png"
        cv2.imwrite(filename,last_frame)
    else: taken = False
