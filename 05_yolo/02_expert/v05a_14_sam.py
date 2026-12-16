import cv2
from ultralytics import SAM
import time

model = SAM("sam_b.pt")

image_path = "05_yolo/02_expert/input01.jpg"

start_time = time.time()

model(image_path, save=True)

end_time = time.time()

model_time = end_time - start_time
print(f"총 추론 시간 : {model_time:.2f}")
print("SAM 추론 완료!")