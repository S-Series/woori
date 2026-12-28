import gradio as gr
from ultralytics import YOLO

model = YOLO("yolo11n.pt")

def det_image(image):
    results = model(image)
    annotated_image = results[0].plot()
    return annotated_image

gr.Interface(
    fn=det_image,
    inputs=gr.Image(type="numpy"),
    outputs=gr.Image(),
    title="YOLO 객체탐지",
    description="업로드 이미지에서 YOLO모델이 객체탐지"
)