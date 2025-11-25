# -- coding: utf-8 --
import os
from collections import defaultdict


def count_boxes_in_txt(txt_path):
    """统计单个TXT文件中的边界框数量和类别分布"""
    box_count = 0
    class_counts = defaultdict(int)

    try:
        with open(txt_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line:  # 忽略空行
                    parts = line.split()
                    if len(parts) >= 5:  # YOLO格式: class_id x_center y_center width height
                        class_id = int(parts[0])
                        class_counts[class_id] += 1
                        box_count += 1
    except Exception as e:
        print(f"读取文件 {txt_path} 出错: {str(e)}")

    return box_count, class_counts


def analyze_txt_folder(txt_folder, class_names=None):
    """
    分析整个文件夹的TXT标注文件
    :param txt_folder: 包含YOLO格式TXT文件的文件夹
    :param class_names: 类别名称列表（可选），如 ['cat', 'dog']
    :return: 总框数, 按文件统计, 按类别统计
    """
    total_boxes = 0
    file_stats = {}
    class_stats = defaultdict(int)

    for filename in os.listdir(txt_folder):
        if not filename.endswith('.txt'):
            continue

        txt_path = os.path.join(txt_folder, filename)
        box_count, class_counts = count_boxes_in_txt(txt_path)

        # 统计文件级别的数据
        file_stats[filename] = {
            'box_count': box_count,
            'classes': dict(class_counts)
        }
        total_boxes += box_count

        # 统计类别级别的数据
        for class_id, count in class_counts.items():
            class_stats[class_id] += count

    # 打印统计结果
    print(f"\n{'=' * 40}")
    print(f"分析结果：{txt_folder}")
    print(f"{'=' * 40}")
    print(f"总文件数: {len(file_stats)}")
    print(f"总边界框数: {total_boxes}")

    print("\n按文件统计（前10个文件）：")
    for i, (fname, stats) in enumerate(list(file_stats.items())[:10]):
        print(f"  {fname}: {stats['box_count']}个框 | 类别分布: {stats['classes']}")
    if len(file_stats) > 10:
        print(f"  ...（共{len(file_stats)}个文件，显示前10个）")

    print("\n按类别统计：")
    if class_names:
        # 如果有类别名称，显示可读性更好的结果
        for class_id, count in sorted(class_stats.items()):
            class_name = class_names[class_id] if class_id < len(class_names) else f'未知类别_{class_id}'
            print(f"  {class_name}({class_id}): {count}个框")
    else:
        # 如果没有类别名称，只显示类别ID
        for class_id, count in sorted(class_stats.items()):
            print(f"  类别 {class_id}: {count}个框")

    print("=" * 40)

    return total_boxes, file_stats, class_stats


# 使用示例
if __name__ == "__main__":
    # 参数配置
    txt_folder = r"C:\Users\小房\Desktop\NEU-CLS\yolo"  # 替换为你的TXT文件夹路径
    class_names = ['inclusion','patches','crazing','pitted','rolled-in','scratches']  # 可选：类别名称列表w


    # 执行分析
    total, file_stats, class_stats = analyze_txt_folder(txt_folder, class_names)

    # 额外：找出没有标注框的文件
    empty_files = [f for f, s in file_stats.items() if s['box_count'] == 0]
    if empty_files:
        print(f"\n警告：发现 {len(empty_files)} 个空标注文件（无边界框）")
        print("空文件列表：", empty_files[:10])  # 最多显示10个
# -- coding: utf-8 --
import os
import xml.etree.ElementTree as ET
from collections import defaultdict


# def count_boxes_in_xml(xml_path):
#     """统计单个XML文件中的边界框数量和类别分布"""
#     box_count = 0
#     class_counts = defaultdict(int)
#
#     try:
#         tree = ET.parse(xml_path)
#         root = tree.getroot()
#
#         for obj in root.findall('object'):
#             class_name = obj.find('name').text
#             class_counts[class_name] += 1
#             box_count += 1
#
#     except Exception as e:
#         print(f"读取文件 {xml_path} 出错: {str(e)}")
#
#     return box_count, class_counts
#
#
# def analyze_xml_folder(xml_folder):
#     """
#     分析整个文件夹的XML标注文件
#     :param xml_folder: 包含XML标注文件的文件夹
#     :return: 总框数, 按文件统计, 按类别统计
#     """
#     total_boxes = 0
#     file_stats = {}
#     class_stats = defaultdict(int)
#
#     for filename in os.listdir(xml_folder):
#         if not filename.endswith('.xml'):
#             continue
#
#         xml_path = os.path.join(xml_folder, filename)
#         box_count, class_counts = count_boxes_in_xml(xml_path)
#
#         # 统计文件级别的数据
#         file_stats[filename] = {
#             'box_count': box_count,
#             'classes': dict(class_counts)
#         }
#         total_boxes += box_count
#
#         # 统计类别级别的数据
#         for class_name, count in class_counts.items():
#             class_stats[class_name] += count
#
#     # 打印统计结果
#     print(f"\n{'=' * 40}")
#     print(f"分析结果：{xml_folder}")
#     print(f"{'=' * 40}")
#     print(f"总文件数: {len(file_stats)}")
#     print(f"总边界框数: {total_boxes}")
#
#     print("\n按文件统计（前10个文件）：")
#     for i, (fname, stats) in enumerate(list(file_stats.items())[:10]):
#         print(f"  {fname}: {stats['box_count']}个框 | 类别分布: {stats['classes']}")
#     if len(file_stats) > 10:
#         print(f"  ...（共{len(file_stats)}个文件，显示前10个）")
#
#     print("\n按类别统计：")
#     for class_name, count in sorted(class_stats.items()):
#         print(f"  {class_name}: {count}个框")
#
#     print("=" * 40)
#
#     return total_boxes, file_stats, class_stats
#
#
# # 使用示例
# if __name__ == "__main__":
#     # 参数配置
#     xml_folder = r"C:\Users\小房\Desktop\猴\xml"  # 替换为你的XML文件夹路径
#
#     # 执行分析
#     total, file_stats, class_stats = analyze_xml_folder(xml_folder)
#
#     # 额外：找出没有标注框的文件
#     empty_files = [f for f, s in file_stats.items() if s['box_count'] == 0]
#     if empty_files:
#         print(f"\n警告：发现 {len(empty_files)} 个空标注文件（无边界框）")
#         print("空文件列表：", empty_files[:10])  # 最多显示10个