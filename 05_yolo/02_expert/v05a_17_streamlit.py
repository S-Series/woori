from ultralytics import solutions

app = solutions.Inference(model="yolo11n.pt")

app.inference()