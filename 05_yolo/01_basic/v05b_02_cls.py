import cv2
from ultralytics import YOLO

model = YOLO("yolo11n-cls.pt")

print(model.names)

# results = model("05_yolo/01_basic/cls_input.jpg")

# result_image = results[0].plot()

# output_path = "./result.jpg"
# cv2.imwrite(output_path, result_image)
# print(f"결과 저장 성공 : {output_path}")