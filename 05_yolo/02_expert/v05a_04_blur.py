import cv2
from ultralytics import solutions

cap = cv2.VideoCapture("05_yolo/02_expert/people_blur.mp4")

blurer=solutions.ObjectBlurrer(
    model="05_yolo/02_expert/yolov11n-face.pt",
    show=False,
    blur_ratio=0.3,
)

while cap.isOpened():
    success, frame = cap.read()

    if not success:
        break

    results = blurer(frame)

    cv2.imshow("Blur", results.plot_im)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

cap.release()
cv2.destroyAllWindows()