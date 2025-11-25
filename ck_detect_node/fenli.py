# -- coding: utf-8 --
# import os
# import shutil
#
#
# def separate_xml_and_images(source_dir, xml_output_dir, img_output_dir,
#                             img_extensions=['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG']):
#     """
#     将XML文件和图片文件分离到两个不同的文件夹
#
#     参数:
#         source_dir: 源文件夹路径（包含XML和图片）
#         xml_output_dir: XML文件输出文件夹
#         img_output_dir: 图片文件输出文件夹
#         img_extensions: 支持的图片扩展名列表
#     """
#     # 创建输出目录（如果不存在）
#     os.makedirs(xml_output_dir, exist_ok=True)
#     os.makedirs(img_output_dir, exist_ok=True)
#
#     # 遍历源文件夹
#     for filename in os.listdir(source_dir):
#         file_path = os.path.join(source_dir, filename)
#
#         # 处理XML文件
#         if filename.lower().endswith('.xml'):
#             shutil.move(file_path, os.path.join(xml_output_dir, filename))
#             print(f"Moved XML: {filename} -> {xml_output_dir}")
#
#         # 处理图片文件
#         elif any(filename.lower().endswith(ext) for ext in img_extensions):
#             shutil.move(file_path, os.path.join(img_output_dir, filename))
#             print(f"Moved Image: {filename} -> {img_output_dir}")
#
#
# # 使用示例
# source_folder = r'C:\Users\小房\Desktop\新建文件夹\新建文件夹'  # 混合文件目录
# xml_folder = r'C:\Users\小房\Desktop\新建文件夹\labels'  # XML输出目录
# img_folder = r'C:\Users\小房\Desktop\新建文件夹\ima'  # 图片输出目录
#
# separate_xml_and_images(source_folder, xml_folder, img_folder)
# -- coding: utf-8 --


import os
import shutil


def separate_txt_and_images(source_dir, txt_output_dir, img_output_dir,
                            img_extensions=['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG'],
                            txt_extension='.txt'):
    """
    将TXT文件和图片文件分离到两个不同的文件夹

    参数:
        source_dir: 源文件夹路径（包含TXT和图片）
        txt_output_dir: TXT文件输出文件夹
        img_output_dir: 图片文件输出文件夹
        img_extensions: 支持的图片扩展名列表
        txt_extension: TXT文件扩展名
    """
    # 创建输出目录（如果不存在）
    os.makedirs(txt_output_dir, exist_ok=True)
    os.makedirs(img_output_dir, exist_ok=True)

    # 遍历源文件夹
    for filename in os.listdir(source_dir):
        file_path = os.path.join(source_dir, filename)

        # 跳过子目录
        if os.path.isdir(file_path):
            continue

        # 处理TXT文件
        if filename.lower().endswith(txt_extension):
            shutil.move(file_path, os.path.join(txt_output_dir, filename))
            print(f"Moved TXT: {filename} -> {txt_output_dir}")

        # 处理图片文件
        elif any(filename.lower().endswith(ext) for ext in img_extensions):
            shutil.move(file_path, os.path.join(img_output_dir, filename))
            print(f"Moved Image: {filename} -> {img_output_dir}")

    print("\n文件分离完成！")


# 使用示例
if __name__ == "__main__":
    source_folder = r'C:\Users\小房\Desktop\images(1)\images\新建文件夹'  # 混合文件目录
    txt_folder = r'C:\Users\小房\Desktop\images(1)\images\labels'  # TXT输出目录
    img_folder = r'C:\Users\小房\Desktop\images(1)\images\ima'  # 图片输出目录

    # 调用函数执行分离
    separate_txt_and_images(source_folder, txt_folder, img_folder)