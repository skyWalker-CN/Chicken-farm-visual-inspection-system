

import os
import shutil
from math import ceil

def split_photos(source_folder, destination_folders):
    # 获取原始文件夹中的所有照片
    photos = [photo for photo in os.listdir(source_folder) if photo.endswith('.jpg') or photo.endswith('.png')]
    total_photos = len(photos)
    photos_per_group = ceil(total_photos / 4)  # 平均每组的照片数量

    # 创建目标文件夹
    for folder in destination_folders:
        os.makedirs(folder, exist_ok=True)

    # 分组并移动照片
    for i in range(4):
        start_index = i * photos_per_group
        end_index = min((i + 1) * photos_per_group, total_photos)
        group_photos = photos[start_index:end_index]

        for photo in group_photos:
            src_path = os.path.join(source_folder, photo)
            dest_path = os.path.join(destination_folders[i], photo)
            shutil.move(src_path, dest_path)

    print("照片已成功分组并移动到目标文件夹中。")

# 原始照片所在文件夹路径
source_folder = "C:\\Users\小房\Desktop\\numbers1"

# 创建目标文件夹
destination_folders = ["C:\\Users\小房\Desktop\\1",
                       "C:\\Users\小房\Desktop\\2",
                       "C:\\Users\小房\Desktop\\3",
                       "C:\\Users\小房\Desktop\\4"]


split_photos(source_folder, destination_folders)

