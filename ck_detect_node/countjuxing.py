import json
import os
from typing import Dict, List, Union


def count_boxes(data: Union[Dict, List]) -> int:
    """
    统计JSON数据中的矩形框数量（支持多种格式）
    支持格式：COCO、VOC、LabelMe、自定义bbox格式
    """
    count = 0

    if isinstance(data, dict):
        # 1. COCO格式检测
        if 'annotations' in data:
            for ann in data['annotations']:
                if isinstance(ann, dict) and 'bbox' in ann:
                    if isinstance(ann['bbox'], list) and len(ann['bbox']) == 4:
                        count += 1

        # 2. VOC格式检测
        if 'object' in data:
            objects = data['object'] if isinstance(data['object'], list) else [data['object']]
            for obj in objects:
                if isinstance(obj, dict) and 'bndbox' in obj:
                    bbox = obj['bndbox']
                    if all(k in bbox for k in ['xmin', 'ymin', 'xmax', 'ymax']):
                        count += 1

        # 3. LabelMe格式检测
        if 'shapes' in data:
            for shape in data['shapes']:
                if isinstance(shape, dict):
                    # 矩形或多边形都计入
                    if shape.get('shape_type') in ['rectangle', 'polygon']:
                        points = shape.get('points', [])
                        if len(points) >= 2:  # 至少两个点
                            count += 1

        # 4. 通用bbox检测
        for key in ['bbox', 'bounding_box', 'box', 'rect']:
            if key in data and isinstance(data[key], list) and len(data[key]) == 4:
                count += 1

        # 递归处理
        for value in data.values():
            count += count_boxes(value)

    elif isinstance(data, list):
        # 处理直接包含bbox的列表
        if len(data) > 0 and isinstance(data[0], list) and len(data[0]) == 4:
            return len(data)

        for item in data:
            count += count_boxes(item)

    return count


def process_file(file_path: str) -> int:
    """处理单个JSON文件"""
    try:
        with open(file_path, 'r', encoding='utf-8-sig') as f:  # 处理BOM头
            try:
                data = json.load(f)
                return count_boxes(data)
            except json.decoder.JSONDecodeError as e:
                print(f"JSON格式错误: {file_path}\n错误信息: {str(e)}")
                return 0
    except UnicodeDecodeError:
        try:
            with open(file_path, 'r', encoding='gbk') as f:  # 尝试GBK编码
                data = json.load(f)
                return count_boxes(data)
        except Exception as e:
            print(f"文件读取失败: {file_path}\n错误信息: {str(e)}")
            return 0
    except Exception as e:
        print(f"处理文件出错: {file_path}\n错误信息: {str(e)}")
        return 0


def batch_process(folder_path: str):
    """批量处理文件夹"""
    if not os.path.isdir(folder_path):
        print(f"错误: {folder_path} 不是有效目录")
        return

    results = {}
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.json'):
            file_path = os.path.join(folder_path, filename)
            box_count = process_file(file_path)
            results[filename] = box_count
            print(f"{filename}: {box_count} 个矩形框")

    total = sum(results.values())
    print(f"\n总计: {total} 个矩形框 (来自 {len(results)} 个文件)")

    # 输出未识别文件
    zero_files = [f for f, c in results.items() if c == 0]
    if zero_files:
        print("\n以下文件未检测到矩形框:")
        print("\n".join(zero_files))
        print("\n建议检查文件格式是否符合支持的标准")


if __name__ == "__main__":
    print("===== JSON矩形框统计工具 =====")
    folder = input("请输入包含JSON文件的文件夹路径: ").strip()

    # 示例文件结构检查
    sample_files = [f for f in os.listdir(folder) if f.endswith('.json')][:1]
    if sample_files:
        print("\n[示例文件结构]")
        with open(os.path.join(folder, sample_files[0]), 'r', encoding='utf-8') as f:
            print(f.read(200) + "...")  # 预览前200个字符

    batch_process(folder)