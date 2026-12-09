# 05. YOLO 기초

ultralytics YOLO11 사전학습 모델로 추론해봄.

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
- 결과 이미지는 루트에 `result_image_det/pose/seg.jpg`로 저장
- `model.names`로 클래스 목록 확인 가능
- n < s < m < l < x 순으로 모델 커짐. n이 제일 가볍고 빠름
- seg 실습에서 입력을 pose_input.jpg 그대로 씀
