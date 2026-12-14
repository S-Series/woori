from ultralytics import YOLO

model = YOLO("yolo11n.pt")

model("05_yolo/01_basic/det_input.jpg", save = True)