import os
import xml.etree.ElementTree as ET

def filter_and_clean_labels(input_dir, output_dir, target_labels):
    """
    只保留指定标签，删除其他标签，并清理无效文件
    :param input_dir: 原始 XML 和图片文件夹路径
    :param output_dir: 修改后的 XML 文件夹路径
    :param target_labels: 要保留的标签列表（如 ['cat', 'dog']）
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 遍历所有 XML 文件
    for filename in os.listdir(input_dir):
        if filename.endswith('.xml'):
            xml_path = os.path.join(input_dir, filename)
            tree = ET.parse(xml_path)
            root = tree.getroot()

            # 筛选目标标签的 <object>
            valid_objects = []
            for obj in root.findall('object'):
                name = obj.find('name').text
                if name in target_labels:
                    valid_objects.append(obj)

            # 如果没有有效标签，删除 XML 和对应图片
            if not valid_objects:
                os.remove(xml_path)  # 删除 XML
                img_extensions = ['.jpg', '.jpeg', '.png']
                for ext in img_extensions:
                    img_path = os.path.join(input_dir, filename.replace('.xml', ext))
                    if os.path.exists(img_path):
                        os.remove(img_path)  # 删除图片
                print(f"Deleted: {filename} (no target labels)")
                continue

            # 如果有有效标签，更新 XML 并保存
            root.clear()  # 清空原有内容
            # 重新添加必要字段（filename, size 等）
            for elem in tree.findall('*'):
                if elem.tag != 'object':
                    root.append(elem)
            # 添加有效 object
            for obj in valid_objects:
                root.append(obj)

            # 保存修改后的 XML
            output_path = os.path.join(output_dir, filename)
            tree.write(output_path, encoding='utf-8', xml_declaration=True)
            print(f"Processed: {filename}")

# 使用示例
input_folder = r'C:\Users\小房\Desktop\images'  # 包含 XML 和图片的文件夹
output_folder = r'C:\Users\小房\Desktop\xml'  # 修改后的 XML 文件夹
target_labels = ['CK', 'BX', 'SG', 'PL', 'FS', 'TL', 'SL']  # 只保留这两个标签

filter_and_clean_labels(input_folder, output_folder, target_labels)

def generate_classes_txt(xml_dir, output_file='classes.txt'):
    """根据修改后的 XML 生成 classes.txt"""
    classes = set()
    for filename in os.listdir(xml_dir):
        if filename.endswith('.xml'):
            tree = ET.parse(os.path.join(xml_dir, filename))
            for obj in tree.findall('object'):
                classes.add(obj.find('name').text)
    with open(output_file, 'w') as f:
        for cls in sorted(classes):
            f.write(f"{cls}\n")

generate_classes_txt(output_folder)  # 生成更新后的 classes.txt