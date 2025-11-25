# -- coding: utf-8 --
import os

# 指定本地文件夹路径
folder_path = 'C:/voc/annotations'

# 使用os模块列出文件夹中的所有内容
contents = os.listdir(folder_path)

# 打印文件夹中的内容
for item in contents:
    item_path = os.path.join(folder_path, item)
    if os.path.isfile(item_path):
        print(f'File: {item}')
    elif os.path.isdir(item_path):
        print(f'Directory: {item}')
