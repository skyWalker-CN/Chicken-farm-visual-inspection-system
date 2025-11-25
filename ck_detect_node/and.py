import os
import shutil
import xml.etree.ElementTree as ET


def filter_and_clean_labels(input_dir, output_dir, target_labels):
    # 调试：打印输入路径内容
    print(f"\n输入目录内容预览: {os.listdir(input_dir)[:5]}")

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for filename in os.listdir(input_dir):
        if not filename.endswith('.xml'):
            continue

        xml_path = os.path.join(input_dir, filename)
        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()
        except Exception as e:
            print(f"解析失败 {filename}: {str(e)}")
            continue

        # 调试：打印原始标签
        original_labels = [obj.find('name').text for obj in root.findall('object')]
        print(f"\n处理 {filename} | 原始标签: {original_labels}")

        valid_objects = []
        for obj in root.findall('object'):
            name = obj.find('name').text
            if name in target_labels:
                valid_objects.append(obj)

        base_name = os.path.splitext(filename)[0]

        if not valid_objects:
            print(f"删除 {filename} (无目标标签)")
            os.remove(xml_path)
            # 查找对应图片
            for ext in ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG']:
                img_path = os.path.join(input_dir, base_name + ext)
                if os.path.exists(img_path):
                    os.remove(img_path)
                    print(f"删除图片 {base_name + ext}")
            continue

        # 重建XML
        new_root = ET.Element(root.tag)
        # 保留非object字段
        for elem in root:
            if elem.tag != 'object':
                new_root.append(elem)
        # 添加有效object
        for obj in valid_objects:
            new_root.append(obj)

        # 保存XML
        output_xml_path = os.path.join(output_dir, filename)
        ET.ElementTree(new_root).write(output_xml_path, encoding='utf-8', xml_declaration=True)
        print(f"保存XML {filename} | 保留标签: {[obj.find('name').text for obj in valid_objects]}")

        # 复制图片
        img_found = False
        for ext in ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG']:
            img_path = os.path.join(input_dir, base_name + ext)
            if os.path.exists(img_path):
                shutil.copy2(img_path, output_dir)
                print(f"复制图片 {base_name + ext}")
                img_found = True
                break
        if not img_found:
            print(f"警告: 未找到 {base_name} 的图片")


# 使用示例
input_folder = r'C:\Users\小房\Desktop\i'
output_folder = r'C:\Users\小房\Desktop\new'
target_labels = ['CK', 'BX', 'SG', 'PL', 'FS', 'TL', 'SL']

print("=== 开始处理 ===")
print(f"目标标签: {target_labels}")
filter_and_clean_labels(input_folder, output_folder, target_labels)
print("=== 处理完成 ===")