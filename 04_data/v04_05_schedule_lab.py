import os 
import cv2 
# ================================
import time
import schedule
# ================================
from datetime import datetime 
# ================================

save_dir = "04_data/captured_images"
os.makedirs(save_dir, exist_ok=True)

def data_collect(print_company_name : str) -> None :
    cap = cv2.VideoCapture(0)
    success, frame = cap.read()

    if success:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(save_dir, f"result_{timestamp}.jpg")

        cv2.imwrite(file_path, frame)
        print(f"{print_company_name}의 데이터가 수집되었습니다 : {file_path}")
    else:
        print("카메라를 찾을 수 없어요")

class Company:
    def __init__(self, company_name : str, schedule_term : int):
        self.company_name = company_name
        self.schedule_term = schedule_term
    def do_schedule(self):
        schedule.every(self.schedule_term).seconds.do(data_collect, self.company_name)

woori_company = Company("우리컴퍼니", 15)
bucheon_company = Company("부천주식회사", 12)

woori_company.do_schedule()
bucheon_company.do_schedule()

# == 스케쥴 진행을 보기위함 ===
while True:
    schedule.run_pending()
    time.sleep(1)