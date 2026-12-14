import cv2
from ultralytics import solutions

cap = cv2.VideoCapture("05_yolo/02_expert/people_distance.mp4")

distance_calculation = solutions.DistanceCalculation(
    model="yolo11n.pt",
    verbose=False,
    show=False,
)

cv2.namedWindow("DT", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("DT", distance_calculation.mouse_event_for_distance)

while cap.isOpened():
    success, frame = cap.read()

    if not success:
        break

    results = distance_calculation(frame)
    annotated_frame = results.plot_im

    distance = results.pixels_distance

    if len(distance_calculation.selected_boxes) == 2:
        if distance < 100:
            state = "위험"
        elif distance < 200:
            state = "주의"
        elif distance < 300:
            state = "보통"
        else:
            state = "안전"

        print(f"거리: {distance:.2f}px | 상태: {state}")

    cv2.imshow("DT", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

cap.release()
cv2.destroyAllWindows()