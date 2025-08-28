import json
import os

# 클래스 통합 매핑
class_map = {
    "페트병류": 0,
    "플라스틱류": 0,
    "캔류": 1,
    "유리병류": 2
}

# 경로 설정
json_dir = "C:/Users/PD Lab STAR/Downloads/2025_ICT/move_files/final"       # JSON 파일들이 있는 폴더
txt_output_dir = "C:/Users/PD Lab STAR/Downloads/2025_ICT/YOLO/dataset/labels/val"      # YOLO .txt 라벨 저장 폴더
os.makedirs(txt_output_dir, exist_ok=True)

for file in os.listdir(json_dir):
    if not file.endswith('.Json'):
        continue

    with open(os.path.join(json_dir, file), 'r', encoding='utf-8') as f:
        data = json.load(f)

    image_name = data["FILE NAME"]
    w, h = map(int, data["RESOLUTION"].split("*"))
    label_lines = []

    for bbox in data["Bounding"]:
        cls_name = bbox["CLASS"]
        if cls_name not in class_map:
            continue  # 미등록 클래스는 건너뜀

        class_id = class_map[cls_name]
        print(f"처리 중: {file}")

        # case 1: x1, y1, x2, y2가 있는 경우
        if "x1" in bbox:
            x1, y1 = int(bbox["x1"]), int(bbox["y1"])
            x2, y2 = int(bbox["x2"]), int(bbox["y2"])
        # case 2: PolygonPoint인 경우 → min/max로 bbox 계산
        elif "PolygonPoint" in bbox:
            points = []
            for point in bbox["PolygonPoint"]:
                for _, val in point.items():
                    x, y = map(int, val.split(","))
                    points.append((x, y))
            x1 = min(p[0] for p in points)
            x2 = max(p[0] for p in points)
            y1 = min(p[1] for p in points)
            y2 = max(p[1] for p in points)
        else:
            continue  # 좌표 정보가 없으면 건너뜀

        # YOLO 포맷: class cx cy w h (정규화된 값)
        cx = ((x1 + x2) / 2) / w
        cy = ((y1 + y2) / 2) / h
        bw = (x2 - x1) / w
        bh = (y2 - y1) / h

        label_lines.append(f"{class_id} {cx:.6f} {cy:.6f} {bw:.6f} {bh:.6f}")

    # 결과 저장
    txt_filename = os.path.splitext(image_name)[0] + '.txt'
    with open(os.path.join(txt_output_dir, txt_filename), 'w') as f:
        f.write('\n'.join(label_lines))