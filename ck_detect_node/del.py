import os
import xml.etree.ElementTree as ET


def remove_suffix_from_xml_names(input_dir, output_dir):
    """
    批量修改 XML 文件，删除 <name> 标签中的下划线及后面的部分
    :param input_dir: 原始 XML 文件夹路径
    :param output_dir: 修改后的 XML 文件夹路径
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)  # 如果输出目录不存在，则创建

    for filename in os.listdir(input_dir):
        if filename.endswith('.xml'):
            input_path = os.path.join(input_dir, filename)
            output_path = os.path.join(output_dir, filename)

            # 解析 XML
            tree = ET.parse(input_path)
            root = tree.getroot()

            # 遍历所有 <object> 修改 <name>
            for obj in root.findall('object'):
                name_tag = obj.find('name')
                if name_tag is not None and '_' in name_tag.text:
                    name_tag.text = name_tag.text.split('_')[0]  # 只保留下划线前的部分

            # 保存修改后的 XML
            tree.write(output_path, encoding='utf-8', xml_declaration=True)
            print(f"Processed: {filename}")


# 使用示例
input_folder = r'C:\Users\小房\Desktop\labels\labels'  # 原始 XML 文件夹
output_folder = r'C:\Users\小房\Desktop\new'  # 修改后的 XML 文件夹
remove_suffix_from_xml_names(input_folder, output_folder)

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

# 使用示例
generate_classes_txt(output_folder)  # 根据修改后的 XML 生成 classes.txt
