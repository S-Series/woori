import cv2
from ultralytics import solutions

cap = cv2.VideoCapture("https://strm2.spatic.go.kr/live/192.stream/playlist.m3u8")

region_points = {
    # "region-01": [(190, 170),(180, 400),(440, 380),(270, 160)]
    "region-01": [(350, 180),(20, 480),(168, 480),(360, 180)],
    "region-02": [(360, 180),(168, 480),(400, 480),(325, 385),(370, 180)],
}

yolo_region = solutions.RegionCounter(
    model="yolo11n.pt",
    region = region_points,
    line_width = 1,
    conf = 0.001
)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    re_frame = cv2.resize(frame, (640, 480))

    results = yolo_region(re_frame)

    cv2.imshow("Region", results.plot_im)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

cap.release()
cv2.destroyAllWindows()