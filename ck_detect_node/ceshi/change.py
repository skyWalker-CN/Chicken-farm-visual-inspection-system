import os

# 指定图片文件夹路径
folder_path = r'C:\Users\小房\Desktop\NEU-CLS\NEU-CLS\C6_scratches'

# 遍历文件夹内所有文件
for index, filename in enumerate(os.listdir(folder_path)):
    # 确保是图片文件，可以根据需要添加更多格式
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
        # 定义新文件名，格式为 'image_编号.扩展名'
        new_name = f'C6_scratches_{index + 1}{os.path.splitext(filename)[1]}'
        # 获取旧文件的完整路径
        old_path = os.path.join(folder_path, filename)
        # 获取新文件的完整路径
        new_path = os.path.join(folder_path, new_name)
        # 重命名文件
        os.rename(old_path, new_path)

print("图片名称修改完成！")
