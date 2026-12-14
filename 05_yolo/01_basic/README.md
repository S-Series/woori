# 05-1. YOLO 기초

ultralytics YOLO11 사전학습 모델로 추론해보고, 분류 모델을 직접 학습시켜봄.

## 태스크별 추론

| 파일 | 태스크 | 모델 |
|---|---|---|
| v05b_02_cls | 분류 | yolo11n-cls.pt |
| v05b_03_det | 탐지 | yolo11n.pt |
| v05b_04_pose | 자세 추정 | yolo11n-pose.pt |
| v05b_05_seg | 분할 | yolo11n-seg.pt |

```python
model = YOLO("yolo11n.pt")
results = model("det_input.jpg")
cv2.imwrite("result.jpg", results[0].plot())
```

- 모델 이름만 바꾸면 태스크가 바뀜. 코드는 거의 같음
- n < s < m < l < x 순으로 모델 커짐. n이 제일 가볍고 빠름
- seg 실습에서 입력을 pose_input.jpg 그대로 씀

## 추론 옵션

| 파일 | 내용 |
|---|---|
| v05b_07_save | `save=True`로 결과 자동 저장 (`runs/detect/predict*`) |
| v05b_08_param | `conf`, `max_det`, `save_txt`, `visualize` |
| v05b_09_class | `classes=[0, 2]`로 사람·자동차만, `iou`로 겹친 박스 정리 |

- `conf` 낮추면 더 많이 잡히지만 오탐도 늘어남
- `visualize=True`는 모델이 어디를 보고 판단하는지 레이어별로 저장
- 클래스 번호는 `model.names`로 확인 (0 사람, 2 자동차)

## 영상 / CCTV 스트림

| 파일 | 내용 |
|---|---|
| v05b_10_stream | `cv2.VideoCapture(m3u8 주소)`로 CCTV 영상 띄우기 |
| v05b_11_stream_yolo | 프레임마다 YOLO 돌려서 자동차만 표시 (yolo11x) |
| v05b_12_puttext | 탐지 개수로 Idle/Safe/Warn/Danger 상태를 화면에 글자로 표시 |

```python
while cap.isOpened():
    success, frame = cap.read()
    results = model(frame)
    cv2.imshow("CCTV", results[0].plot())
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
```

- 영상은 결국 이미지(프레임) 반복
- `count is 0`은 경고 남. 숫자 비교는 `count == 0`으로 써야 함
- yolo11x는 정확하지만 무거워서 실시간에선 느림

## 분류 모델 직접 학습

같은 방법으로 두 번 해봄. 둘 다 `yolo11n-cls.pt` fine-tuning, `imgsz=256`, `seed=0`.

```python
model = YOLO("yolo11n-cls.pt")
model.train(data="dataset", imgsz=256, epochs=50, batch=16, device=0, name="exp1")
```

데이터셋은 폴더 이름이 곧 클래스 이름.
```
dataset/
├── train/클래스A, 클래스B ...
├── val/...
└── test/...
```

### 표정 분류 (`make_cls_yolo_model`)
- happy / normal / sad, 클래스당 98장 (train 70 / val 14 / test 14)
- exp1 기준선, exp2 batch 4, exp3 epochs 30으로 비교
- val 정확도 같을 땐 val loss로 골라서 exp2 선택. test 42장 전부 맞힘
- 제일 많이 헷갈린 건 sad → normal
- 자세한 내용은 [REPORT.md](make_cls_yolo_model/REPORT.md)

### 라켓 종목 분류 (`make_cls_yolo_racket`)
- badminton / squash / tennis, train 약 70 / val 15 / test 15
- exp1~3 모두 best val 정확도 95.6%로 같게 나옴
- 데이터랑 결과는 `.gitignore`로 올리지 않음

### 배운 점
- val로 모델 고르고 test는 마지막에 한 번만 봄
- 데이터가 적으면 1~2장 차이가 정확도로 크게 보임
- batch를 줄이면 시간은 늘지만 과적합이 줄 수 있음
