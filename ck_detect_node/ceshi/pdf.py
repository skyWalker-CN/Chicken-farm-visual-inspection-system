import os
import xml.etree.ElementTree as ET

def xml_to_txt(xml_folder, txt_folder, class_list):
    """
    将VOC格式的XML标注文件转换为YOLO格式的TXT文件
    :param xml_folder: XML文件所在文件夹路径
    :param txt_folder: 输出TXT文件夹路径
    :param class_list: 类别列表，如 ['cat', 'dog']
    """
    if not os.path.exists(txt_folder):
        os.makedirs(txt_folder)

    for xml_file in os.listdir(xml_folder):
        if not xml_file.endswith('.xml'):
            continue

        xml_path = os.path.join(xml_folder, xml_file)
        tree = ET.parse(xml_path)
        root = tree.getroot()

        # 获取图片尺寸
        size = root.find('size')
        img_width = int(size.find('width').text)
        img_height = int(size.find('height').text)

        # 准备TXT内容
        txt_content = []
        for obj in root.iter('object'):
            cls = obj.find('name').text
            if cls not in class_list:
                continue

            class_id = class_list.index(cls)
            bbox = obj.find('bndbox')
            xmin = float(bbox.find('xmin').text)
            ymin = float(bbox.find('ymin').text)
            xmax = float(bbox.find('xmax').text)
            ymax = float(bbox.find('ymax').text)

            # 转换为YOLO格式（中心点+宽高，归一化）
            x_center = (xmin + xmax) / 2 / img_width
            y_center = (ymin + ymax) / 2 / img_height
            width = (xmax - xmin) / img_width
            height = (ymax - ymin) / img_height

            txt_content.append(f"{class_id} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}")

        # 写入TXT文件（与XML同名）
        txt_file = os.path.splitext(xml_file)[0] + '.txt'
        txt_path = os.path.join(txt_folder, txt_file)
        with open(txt_path, 'w') as f:
            f.write('\n'.join(txt_content))
        print(f"Converted: {xml_file} → {txt_file}")

# 使用示例
if __name__ == "__main__":
    xml_folder = r"C:\Users\小房\Desktop\labels\labels"  # 替换为你的XML文件夹路径
    txt_folder = r"C:\Users\小房\Desktop\yolo"     # 输出TXT文件夹路径
    class_list = ['cat', 'dog']    # 你的类别列表
    xml_to_txt(xml_folder, txt_folder, class_list)