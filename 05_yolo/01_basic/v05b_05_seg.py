import cv2
from ultralytics import YOLO

yolo_model = YOLO("yolo11n-seg.pt")

results = yolo_model("05_yolo/01_basic/pose_input.jpg")

result_image = results[0].plot()

output_path = "./result_image_seg.jpg"
cv2.imwrite(output_path, result_image)
print("finished")