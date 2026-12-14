import cv2
from ultralytics import YOLO

cap = cv2.VideoCapture("https://strm2.spatic.go.kr/live/201.stream/playlist.m3u8")

model = YOLO("yolo11n.pt")

while cap.isOpened() :
    success, frame = cap.read()

    if not success:
        break

    results = model.track(frame, persist=True)

    annotated_frame = results[0].plot()

    cv2.imshow("window", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()