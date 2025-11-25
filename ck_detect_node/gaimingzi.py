# -- coding: utf-8 --
import os

# 定义文件所在的路径
folder_path = 'C:\\Users\小房\Desktop\Viral diseases White tail disease'

# 定义新的文件名前缀
new_name_prefix = 'Viral diseases White tail'

# 遍历文件夹中的所有文件
for count, filename in enumerate(os.listdir(folder_path)):
    # 获取文件扩展名
    file_extension = os.path.splitext(filename)[1]

    # 构造新的文件名，使用数字递增
    new_name = f"{new_name_prefix}_{count + 1}{file_extension}"

    # 原始文件的完整路径
    old_file = os.path.join(folder_path, filename)

    # 新文件的完整路径
    new_file = os.path.join(folder_path, new_name)

    # 重命名文件
    os.rename(old_file, new_file)

print("文件重命名完成！")
