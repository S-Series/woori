from ultralytics import YOLO

model = YOLO("yolo11n.pt")

# print(model.names)

model(
    "05_yolo/01_basic/yolo_09_input.jpg", 
    save = True,
    classes=[0, 2],
    iou=0.01
)
