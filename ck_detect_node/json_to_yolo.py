# -- coding: utf-8 --
import json
import os
from collections import defaultdict


def json_to_yolo(json_dir, output_dir, class_list=None):
    """
    将LabelMe JSON标注转换为YOLO格式
    :param json_dir: 包含JSON文件的目录
    :param output_dir: 输出TXT文件的目录
    :param class_list: 可选的类别列表（若为None则自动从JSON提取）
    """
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)

    # 检查json模块是否正常
    try:
        test_data = json.loads('{"test": 1}')  # 测试json模块
    except AttributeError:
        raise ImportError("json模块异常，请检查Python环境")

    # 自动提取类别（如果未提供）
    if class_list is None:
        class_list = set()
        for json_file in os.listdir(json_dir):
            if not json_file.endswith('.json'):
                continue
            with open(os.path.join(json_dir, json_file), 'r', encoding='utf-8') as f:
                try:
                    data = json.load(f)  # 这里使用json.load()
                    for shape in data.get('shapes', []):
                        class_list.add(shape['label'])
                except Exception as e:
                    print(f"解析 {json_file} 出错: {str(e)}")
                    continue
        class_list = sorted(list(class_list))

    # 写入classes.txt
    with open(os.path.join(output_dir, 'classes.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(class_list))

    # 统计信息
    stats = defaultdict(int)
    converted_count = 0

    # 处理每个JSON文件
    for json_file in os.listdir(json_dir):
        if not json_file.endswith('.json'):
            continue

        json_path = os.path.join(json_dir, json_file)
        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)  # 这里使用json.load()

            # 获取图像尺寸
            img_width = data.get('imageWidth', 0)
            img_height = data.get('imageHeight', 0)
            if img_width <= 0 or img_height <= 0:
                print(f"警告: {json_file} 缺少有效的图像尺寸")
                continue

            # 准备YOLO格式内容
            yolo_lines = []
            for shape in data.get('shapes', []):
                label = shape.get('label', '')
                shape_type = shape.get('shape_type', '')

                # 只处理多边形和矩形
                if shape_type not in ['polygon', 'rectangle']:
                    continue

                # 获取类别ID
                try:
                    class_id = class_list.index(label)
                except ValueError:
                    print(f"警告: {json_file} 中存在未定义类别 '{label}'，已跳过")
                    continue

                # 转换坐标
                points = shape.get('points', [])
                if shape_type == 'rectangle' and len(points) >= 2:
                    # 矩形转多边形（左上+右下两个点）
                    x1, y1 = points[0]
                    x2, y2 = points[1]
                    points = [[x1, y1], [x2, y1], [x2, y2], [x1, y2]]

                if len(points) < 3:  # 至少需要3个点构成多边形
                    continue

                # 多边形转YOLO格式（归一化中心坐标+宽高）
                xs = [p[0] for p in points if len(p) >= 2]
                ys = [p[1] for p in points if len(p) >= 2]

                if not xs or not ys:
                    continue

                x_min, x_max = min(xs), max(xs)
                y_min, y_max = min(ys), max(ys)

                # 计算中心点和宽高（归一化）
                x_center = (x_min + x_max) / 2 / img_width
                y_center = (y_min + y_max) / 2 / img_height
                width = (x_max - x_min) / img_width
                height = (y_max - y_min) / img_height

                # 确保坐标在0-1之间
                x_center = max(0, min(1, x_center))
                y_center = max(0, min(1, y_center))
                width = max(0, min(1, width))
                height = max(0, min(1, height))

                yolo_lines.append(f"{class_id} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}")
                stats[label] += 1

            # 写入TXT文件
            if yolo_lines:
                txt_filename = os.path.splitext(json_file)[0] + '.txt'
                with open(os.path.join(output_dir, txt_filename), 'w', encoding='utf-8') as f:
                    f.write('\n'.join(yolo_lines))
                converted_count += 1

        except Exception as e:
            print(f"处理 {json_file} 时出错: {str(e)}")
            continue

    # 打印统计信息
    print(f"\n转换完成！共处理 {converted_count} 个文件")
    print("类别分布统计:")
    for label, count in sorted(stats.items(), key=lambda x: x[1], reverse=True):
        print(f"  {label}: {count} 个标注框")


# 使用示例
if __name__ == "__main__":
    # 参数配置
    json_dir = r"C:\Users\小房\Desktop\11(1)\11\json"  # JSON文件目录
    output_dir = r"C:\Users\小房\Desktop\11(1)\11\yolo"  # 输出目录

    # 检查json模块是否被覆盖
    import json

    print(f"json模块路径: {json.__file__}")  # 应该显示标准库路径

    # 可选：预定义类别列表（保持顺序一致）
    class_list = ["water"]  # 如果为None则自动从JSON提取

    # 执行转换
    json_to_yolo(json_dir, output_dir, class_list)

