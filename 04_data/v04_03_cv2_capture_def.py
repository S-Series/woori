import os
import cv2
from datetime import datetime

save_dir = "04_data/captured_images"
os.makedirs(save_dir, exist_ok=True)

def capture_image() -> None :
    cap = cv2.VideoCapture(0)
    success, frame = cap.read()

    if success:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  # 예: 20260510_143022
        file_path = os.path.join(save_dir, f"result_{timestamp}.jpg")

        cv2.imwrite(file_path, frame)
        print(f"사진이 저장됐습니다: {file_path}")
    else:
        print("카메라를 찾을 수 없어요")