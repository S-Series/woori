import cv2
from ultralytics import YOLO

model = YOLO("yolo11n.pt")

stream_url = "https://strm2.spatic.go.kr/live/201.stream/playlist.m3u8"
cap = cv2.VideoCapture(stream_url)

while cap.isOpened() :
    success, frame = cap.read()
    if not success:
        print("")
        break

    results = model(frame)
    annotated_frame = results[0].plot()
    count = len(results[0].boxes)

    if count is 0:
        status = "Idle"
        color = (255, 255, 255)

    elif count < 3:
        status = "Safe"
        color = (175, 175, 255)

    elif count < 6:
        status = "Warn"
        color = (100, 100, 255)

    else :
        status = "Danger"
        color = (0, 0, 255) 

    cv2.putText(
        annotated_frame,
        f"Detected : {count}, {status}",
        (10,30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        color,
        2
    )

    cv2.imshow("CCTV", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
