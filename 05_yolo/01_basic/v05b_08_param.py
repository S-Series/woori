from ultralytics import YOLO

model = YOLO("yolo11n.pt")

model(
    "05_yolo/01_basic/det_input.jpg",
    save=True,
    conf=0.1,
    max_det=3,
    save_txt=True,
    visualize=True  #! 모델이 어디를 보고 판단하는지
)