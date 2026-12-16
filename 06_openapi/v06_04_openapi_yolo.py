import cv2
from ultralytics import YOLO
from v06_03_openapi_def import its_cctv

test_url = its_cctv(100)
cap = cv2.VideoCapture(test_url)

model = YOLO("yolo11n.pt")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break;

    results = model(frame)

    cv2.namedWindow("ITS_YOLO", cv2.WINDOW_NORMAL)
    cv2.imshow("ITS_YOLO", results[0].plot())

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()