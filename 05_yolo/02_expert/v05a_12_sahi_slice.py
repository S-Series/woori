from sahi.predict import get_sliced_prediction
from sahi import AutoDetectionModel

model_path = "yolo11n.pt"

model = AutoDetectionModel.from_pretrained(
    model_type="ultralytics",
    model_path=model_path,
    confidence_threshold=0.4
)