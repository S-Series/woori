# from ultralytics import YOLO
# 
# model = YOLO("yolo11n.pt")
# 
# # print(model.names)
# 
# model(
#     "05_yolo/01_basic/people_distance.mp4", 
#     save = True,
# )
# 

import cv2
from ultralytics import YOLO

stream_url = "https://strm2.spatic.go.kr/live/201.stream/playlist.m3u8"
cap = cv2.VideoCapture(stream_url)

while cap.isOpened() :
    success, frame = cap.read()
    if not success:
        print("")
        break

    cv2.imshow("CCTV", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
