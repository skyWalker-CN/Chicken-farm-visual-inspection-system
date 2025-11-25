import os
import shutil

def count_images_by_number(source_folder):
    counts = {}
    for filename in os.listdir(source_folder):
        if filename.endswith('.jpg') or filename.endswith('.png'):
            number = filename.split('_')[0]
            counts[number] = counts.get(number, 0) + 1
    return counts

def filter_and_move_photos(source_folder, target_folder, target_count_per_number):
    counts = count_images_by_number(source_folder)
    os.makedirs(target_folder, exist_ok=True)
    for number, count in counts.items():
        if count > target_count_per_number:
            print(f"数字 '{number}' 中的照片数量超过目标数量，将进行过滤和移动...")
            # 遍历源文件夹中的文件，找到对应数字的照片并移动到目标文件夹中
            moved_count = 0
            for filename in os.listdir(source_folder):
                if filename.startswith(number):
                    # 检查移动的数量是否已经达到目标数量
                    if moved_count >= target_count_per_number:
                        break
                    # 移动照片到目标文件夹
                    shutil.move(os.path.join(source_folder, filename), os.path.join(target_folder, filename))
                    moved_count += 1
            print(f"数字 '{number}' 中的照片已经过滤和移动，保留了 {target_count_per_number} 张。")
        else:
            print(f"数字 '{number}' 中的照片数量未超过目标数量，无需过滤和移动。")

# 示例用法
source_folder = "C:\\Users\小房\Desktop\copy"
target_folder = "C:\\Users\小房\Desktop\copy1"
target_count_per_number = 72  # 每个数字保留数量

filter_and_move_photos(source_folder, target_folder, target_count_per_number)








