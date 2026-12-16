import cv2
# from ultralytics import solutions

cap = cv2.VideoCapture("https://strm2.spatic.go.kr/live/192.stream/playlist.m3u8")

points = []

def mouse_callback(event, x, y, flags, param)->None:
    """
    """
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x,y))
        print(f"debug => (x, y) = ({x}, {y})")

cv2.namedWindow("GetXY", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("GetXY", mouse_callback)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    re_frame = cv2.resize(frame, (640, 480))

    # results = yolo_region(re_frame)

    #cv2.imshow("Region", results.plot_im)
    cv2.imshow("GetXY", re_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

cap.release()
cv2.destroyAllWindows()

#@ 클릭순서는 반시계방향
