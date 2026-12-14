import os
import cv2
from ultralytics import solutions

cap = cv2.VideoCapture("https://strm3.spatic.go.kr/live/288.stream/playlist.m3u8")

# 메일 계정 정보는 코드에 적지 않고 환경변수로 받음
from_email = os.environ["ALARM_FROM_EMAIL"]
to_email = os.environ["ALARM_TO_EMAIL"]
password = os.environ["ALARM_APP_PASSWORD"]

google_alarm = solutions.SecurityAlarm(
    model="yolo11n.pt",
    classes=[0,2],
    records=2
)

google_alarm.authenticate(from_email, password, to_email)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("스트림 읽기 실패 . . .")
        break

    results = google_alarm(frame)

    cv2.imshow("SECURITY ALARM", results.plot_im)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

cap.release()
cv2.destroyAllWindows()