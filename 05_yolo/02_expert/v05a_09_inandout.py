from ultralytics import solutions
import cv2

cap = cv2.VideoCapture("http://210.99.70.120:1935/live/cctv013.stream/playlist.m3u8")

count_points = [(234, 407), (620, 340)]   # 좌하 → 우상 사선

counter = solutions.ObjectCounter(
    model="yolo11n.pt",
    show=False,        
    region=count_points
)

# 4. 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break

    re_frame = cv2.resize(frame, (640, 480))

    results = counter(re_frame)

    cv2.imshow("IN/OUT COUNT", results.plot_im)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Q 키를 눌러서 종료")
        break

cap.release()
cv2.destroyAllWindows()