from ultralytics import YOLO

if __name__ == '__main__':
    model = YOLO("yolov8s.pt")
    model.train(
        data="./dataset/data.yaml",
        epochs=80,
        imgsz=640,
        batch=4,
        workers=2,
        device=0,
        patience=20
    )

    # model = YOLO("runs/detect/train3/weights/last.pt")
    # model.train(resume=True)