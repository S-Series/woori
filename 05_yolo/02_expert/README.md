# 05-2. YOLO 응용 (solutions)

`ultralytics.solutions`에 이미 만들어진 기능들을 CCTV 스트림이나 영상에 붙여봄.

| 파일 | 기능 | 사용한 것 |
|---|---|---|
| v05a_01_track | 객체 추적 (ID 유지) | `model.track(frame, persist=True)` |
| v05a_02_heatmap | 많이 지나간 곳을 색으로 | `solutions.Heatmap` |
| v05a_03_alaram | 사람/차 감지되면 메일 알림 | `solutions.SecurityAlarm` |
| v05a_04_blur | 얼굴 자동 블러 | `solutions.ObjectBlurrer` + 얼굴 모델 |
| v05a_05_distance | 클릭한 두 객체 사이 거리 | `solutions.DistanceCalculation` |

공통 구조는 다 같음.

```python
cap = cv2.VideoCapture("영상 또는 m3u8 주소")
tool = solutions.Heatmap(model="yolo11n.pt", show=False)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break
    results = tool(frame)
    cv2.imshow("window", results.plot_im)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
```

## 메모

- `track`에서 `persist=True` 안 주면 프레임마다 ID가 새로 매겨짐
- 블러는 `blur_ratio`로 세기 조절, 얼굴 전용 모델(`yolov11n-face.pt`) 따로 씀
- 거리는 픽셀 단위라 실제 거리랑은 다름. 100px 미만 위험 / 200 주의 / 300 보통 / 그 이상 안전으로 나눠봄
- 메일 알림은 Gmail 앱 비밀번호가 필요함. 코드에 직접 쓰지 말고 환경변수로 넣기

```powershell
$env:ALARM_FROM_EMAIL = "보내는 메일"
$env:ALARM_TO_EMAIL = "받는 메일"
$env:ALARM_APP_PASSWORD = "앱 비밀번호"
python 05_yolo/02_expert/v05a_03_alaram.py
```
