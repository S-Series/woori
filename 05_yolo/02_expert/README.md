# 05-2. YOLO 응용 (solutions)

`ultralytics.solutions`에 이미 만들어진 기능들을 CCTV 스트림이나 영상에 붙여봄.

| 파일 | 기능 | 사용한 것 |
|---|---|---|
| v05a_01_track | 객체 추적 (ID 유지) | `model.track(frame, persist=True)` |
| v05a_02_heatmap | 많이 지나간 곳을 색으로 | `solutions.Heatmap` |
| v05a_03_alaram | 사람/차 감지되면 메일 알림 | `solutions.SecurityAlarm` |
| v05a_04_blur | 얼굴 자동 블러 | `solutions.ObjectBlurrer` + 얼굴 모델 |
| v05a_05_distance | 클릭한 두 객체 사이 거리 | `solutions.DistanceCalculation` |
| v05a_07_region | 다각형 영역별 객체 수 세기 | `solutions.RegionCounter` |
| v05a_08_get_region | 화면 클릭해서 영역 좌표 따기 | `cv2.setMouseCallback` |
| v05a_09_inandout | 선을 넘어가는 객체 IN/OUT 카운트 | `solutions.ObjectCounter` |
| v05a_13_speed | 차량 속도 추정 | `solutions.SpeedEstimator` |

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

## 작은 객체 탐지 (SAHI)

큰 이미지를 잘게 잘라서 각각 추론한 뒤 합치면, 멀리 있는 작은 차도 잡힘.

| 파일 | 내용 |
|---|---|
| v05a_10_sahi_setup | 예제 이미지 받기 (`demo_data/`) |
| v05a_11_sahi_basic | 자르지 않고 그냥 추론 → `sahi/result_org` |
| v05a_12_sahi_slice | 잘라서 추론(`get_sliced_prediction`) (작성 중, 모델 불러오기까지) |

## 분할 · 기타

| 파일 | 내용 | 사용한 것 |
|---|---|---|
| v05a_14_sam | 이미지 전체를 자동 분할, 추론 시간 측정 | `SAM("sam_b.pt")` |
| v05a_15_fast_sam | 글(`texts="candle"`)로 원하는 것만 분할 | `FastSAM("FastSAM-s.pt")` |
| v05a_16_search | 글로 이미지 검색하는 웹 앱 | `solutions.SearchApp` |
| v05a_17_streamlit | 웹에서 업로드/웹캠 추론 | `solutions.Inference` |

```bash
streamlit run 05_yolo/02_expert/v05a_17_streamlit.py
```

- 영역 좌표는 v05a_08로 클릭해서 따고, 반시계 방향으로 찍음
- SAHI는 조각 수만큼 추론해서 느림. 작은 객체가 많을 때만 씀
- SAM은 정확하지만 느리고, FastSAM은 빠르고 글로 대상 지정 가능
