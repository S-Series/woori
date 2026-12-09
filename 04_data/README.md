# 04. 데이터 수집 / 증강 / 라벨링

| 파일 | 내용 |
|---|---|
| v04_03_cv2_capture | 웹캠으로 사진 한 장 찍어서 저장 |
| v04_03_cv2_capture_def | 위 코드 함수로 분리 |
| v04_05_schdule | 5초마다 자동 촬영 |
| v04_05_schedule_lab | 클래스로 회사별 촬영 주기 다르게 |
| v04_06_argumentation | 이미지 증강 5종 |

## OpenCV 촬영

```python
cap = cv2.VideoCapture(0)
success, frame = cap.read()
cv2.imwrite(path, frame)
cap.release()
```

- 파일명에 `datetime.now().strftime("%Y%m%d_%H%M%S")` 넣어서 덮어쓰기 방지
- 함수 버전엔 `cap.release()`를 빼먹었음

## schedule

```python
schedule.every(5).seconds.do(함수, 인자)
while True:
    schedule.run_pending()
    time.sleep(1)
```

lab에서는 `Company("우리컴퍼니", 15)`처럼 회사마다 주기를 다르게 줌.

## 증강 (Pillow)

회전(`rotate`), 밝기(`Brightness`), 대비(`Contrast`), 좌우반전(`mirror`), 평활화(`equalize`)
원본 1장으로 6장 만들고 matplotlib `subplots(2, 3)`으로 비교함.

## 라벨링 (Roboflow)

- 6장 올려서 `person` 클래스로 박스 침, 512x512로 리사이즈
- YOLOv11 형식으로 export → `yolov11/` 폴더
- 라벨 txt 한 줄 = `class x_center y_center width height` (0~1 정규화)
