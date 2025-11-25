# -- coding: utf-8 --
import os
import xml.etree.ElementTree as ET


def xml_to_txt(xml_folder, txt_folder, class_list):
    """
    将VOC格式的XML标注文件转换为YOLO格式的TXT文件，并生成classes.txt
    :param xml_folder: XML文件所在文件夹路径
    :param txt_folder: 输出TXT文件夹路径
    :param class_list: 类别列表，如 ['cat', 'dog']
    """
    # 创建输出文件夹
    os.makedirs(txt_folder, exist_ok=True)

    # 生成classes.txt
    classes_path = os.path.join(txt_folder, "classes.txt")
    with open(classes_path, 'w') as f:
        f.write('\n'.join(class_list))
    print(f"生成类别文件: {classes_path}")

    # 处理每个XML文件
    for xml_file in os.listdir(xml_folder):
        if not xml_file.endswith('.xml'):
            continue

        xml_path = os.path.join(xml_folder, xml_file)
        try:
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

                # 坐标校验
                if xmax <= xmin or ymax <= ymin:
                    print(f"警告: {xml_file} 中存在无效标注框（xmax<=xmin或ymax<=ymin）")
                    continue

                # 转换为YOLO格式（归一化中心坐标和宽高）
                x_center = (xmin + xmax) / 2 / img_width
                y_center = (ymin + ymax) / 2 / img_height
                width = (xmax - xmin) / img_width
                height = (ymax - ymin) / img_height

                # 边界检查（确保坐标在0-1之间）
                x_center = max(0, min(1, x_center))
                y_center = max(0, min(1, y_center))
                width = max(0, min(1, width))
                height = max(0, min(1, height))

                txt_content.append(f"{class_id} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}")

            # 写入TXT文件
            txt_file = os.path.splitext(xml_file)[0] + '.txt'
            txt_path = os.path.join(txt_folder, txt_file)
            with open(txt_path, 'w') as f:
                f.write('\n'.join(txt_content))
            print(f"转换成功: {xml_file} → {txt_file}")

        except Exception as e:
            print(f"处理文件 {xml_file} 时出错: {str(e)}")


if __name__ == "__main__":
    # 参数配置
    xml_folder = r"C:\Users\小房\Desktop\标注\yolo"  # 替换为你的XML文件夹路径
    txt_folder = r"C:\Users\小房\Desktop\标注\labels"  # 输出文件夹路径
    class_list = ['三角', '方形', '十字']  # 必须与XML中的类别名称完全一致

    # 执行转换
    xml_to_txt(xml_folder, txt_folder, class_list)