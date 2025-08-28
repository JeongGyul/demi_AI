import os
import shutil

def move_files(src_root, dst_root):
    if not os.path.exists(dst_root):
        os.makedirs(dst_root)  # 대상 폴더가 없으면 생성
    
    # 모든 하위 폴더와 파일을 순회
    for dirpath, dirnames, filenames in os.walk(src_root):
        for filename in filenames:
            src_file = os.path.join(dirpath, filename)
            dst_file = os.path.join(dst_root, filename)
            
            # 파일이 이미 존재하면 이름 변경하여 이동
            counter = 1
            while os.path.exists(dst_file):
                name, ext = os.path.splitext(filename)
                new_filename = f"{name}_{counter}{ext}"
                dst_file = os.path.join(dst_root, new_filename)
                counter += 1
            
            shutil.move(src_file, dst_file)
            print(f"Moved: {src_file} -> {dst_file}")

# 사용 예시
src_folder = 'C:/Users/PD Lab STAR/Downloads/2025_ICT/move_files/original'  # 원본 폴더 경로
dst_folder = 'C:/Users/PD Lab STAR/Downloads/2025_ICT/YOLO/dataset/images/val'  # 이동할 대상 폴더 경로

move_files(src_folder, dst_folder)
