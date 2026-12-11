from ultralytics import YOLO


# if __name__ == "__main__":
#     model = YOLO("yolo11n-cls.pt")

#     model.train(
#         data="dataset", imgsz=256, device=0, seed=0,
#         epochs=2, batch=16, name="test"
#     )

if __name__ == "__main__":
    model = YOLO("yolo11n-cls.pt")

    model.train(
        data="dataset", imgsz=256, device=0, seed=0,
        epochs=50, batch=16, name="exp1"
    )

# if __name__ == "__main__":
#     model = YOLO("yolo11n-cls.pt")

#     model.train(
#         data="dataset", imgsz=256, device=0, seed=0,
#         epochs=50, batch=4, name="exp2"
#     )

# if __name__ == "__main__":
#     model = YOLO("yolo11n-cls.pt")

#     model.train(
#         data="dataset", imgsz=256, device=0, seed=0,
#         epochs=30, batch=16, name="exp3"
#     )