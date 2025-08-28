from ultralytics import YOLO

def main():
    # .pt 모델 로드
    model = YOLO('./runs/detect/train6/weights/best.pt')

    # 모델 검증 실행
    metrics = model.val(data='./dataset/data.yaml', imgsz=640)
    print("Validation metrics:")
    print(f"mAP50-95: {metrics.box.map}")
    print(f"mAP50: {metrics.box.map50}")

# 이 스크립트 파일이 직접 실행될 때만 main() 함수를 호출하도록 보호
if __name__ == '__main__':
    main()