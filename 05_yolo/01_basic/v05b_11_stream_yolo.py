import cv2
from ultralytics import YOLO

model = YOLO("yolo11x.pt")

stream_url = "https://strm2.spatic.go.kr/live/201.stream/playlist.m3u8"
cap = cv2.VideoCapture(stream_url)

while cap.isOpened() :
    success, frame = cap.read()
    if not success:
        print("")
        break

    results = model(frame, conf=0.1, verbose=False, classes=2)
    annotated_frame = results[0].plot()

    cv2.imshow("CCTV", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
