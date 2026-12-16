import cv2
from ultralytics import FastSAM
import time

model = FastSAM("FastSAM-s.pt")

image_path = "05_yolo/02_expert/input01.jpg"

start_time = time.time()

results = model(image_path, texts="candle", save=True)

output_path = "output_result.jpg"
output_image = results[0].plot()

cv2.imwrite(output_path, output_image)