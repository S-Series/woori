import cv2
from ultralytics import solutions

cap = cv2.VideoCapture("http://210.99.70.120:1935/live/cctv013.stream/playlist.m3u8")

model = solutions.SpeedEstimator(
    model="yolo11n.pt",
    classes=2,
    line_width=1,
    meter_per_pixel=0.5,
    max_speed=120
)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break;

    results = model(frame)

    cv2.imshow("Spd", results.plot_im)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Q 키를 눌러서 종료")
        break

cap.release()
cv2.destroyAllWindows()