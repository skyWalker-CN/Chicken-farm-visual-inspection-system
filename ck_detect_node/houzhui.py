import os


def convert_image_extensions(folder_path, target_ext='.jpg'):
    """
    将文件夹中所有图片文件后缀统一改为指定格式（默认.jpg）
    支持格式：.png, .jpeg, .bmp, .tiff, .webp, .gif, .jfif
    """
    # 支持的原始图片格式（新增.jfif）
    image_extensions = ['.png', '.jpeg', '.bmp', '.tiff', '.webp', '.gif', '.jfif']

    for filename in os.listdir(folder_path):
        basename, ext = os.path.splitext(filename)
        ext = ext.lower()  # 统一转小写比较

        if ext in image_extensions and ext != target_ext:
            old_path = os.path.join(folder_path, filename)
            new_path = os.path.join(folder_path, basename + target_ext)

            # 避免覆盖已存在的文件
            if os.path.exists(new_path):
                new_path = os.path.join(folder_path, f"{basename}_converted{target_ext}")

            os.rename(old_path, new_path)
            print(f"Renamed: {filename} -> {os.path.basename(new_path)}")


# 使用示例
convert_image_extensions(r'C:\Users\小房\Desktop\气泡图片\气泡图片')