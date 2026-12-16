from sahi.predict import get_prediction
from sahi import AutoDetectionModel

model_path = "yolo11n.pt"

detection_model = AutoDetectionModel.from_pretrained(
    model_type="ultralytics",
    model_path=model_path
)

results = get_prediction(
    "demo_data/small-vehicles1.jpeg",
    detection_model = detection_model
)

results.export_visuals(export_dir="sahi/", file_name="result_org")

print(f"탐지 수: {len(results.object_prediction_list)}")
print("기본 추론 완료")