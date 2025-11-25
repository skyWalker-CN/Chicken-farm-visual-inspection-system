import json
import os
from typing import Dict, List, Union


def count_polygons(data: Union[Dict, List]) -> int:
    """
    递归统计 JSON 数据中的多边形框数量
    支持多种常见标注格式：
    - COCO 格式（annotations中的segmentation）
    - YOLO/LabelMe 格式（shapes中的polygon类型）
    - VGG Image Annotator 格式（regions中的shape_attributes）
    - 自定义格式（polygons/polygon_list）
    """
    count = 0
    if isinstance(data, dict):
        # 检查常见标注格式
        if 'annotations' in data:  # COCO 格式
            for ann in data['annotations']:
                if 'segmentation' in ann and isinstance(ann['segmentation'], list):
                    # COCO的segmentation字段是多边形坐标列表
                    count += 1
        elif 'shapes' in data:  # YOLO/LabelMe 格式
            count += len([shape for shape in data['shapes']
                          if shape.get('shape_type', '').lower() in ['polygon', 'polyline']])
        elif 'regions' in data:  # VGG Image Annotator 格式
            for region in data['regions'].values():
                if region['shape_attributes'].get('name', '') == 'polygon':
                    count += 1
        elif 'polygons' in data:  # 自定义格式1
            count += len(data['polygons'])
        elif 'polygon_list' in data:  # 自定义格式2
            count += len(data['polygon_list'])

        # 递归检查其他键
        for value in data.values():
            count += count_polygons(value)
    elif isinstance(data, list):
        for item in data:
            count += count_polygons(item)
    return count


def process_json_file(file_path: str) -> int:
    """处理单个 JSON 文件并返回多边形框数量"""
    try:
        with open(file_path, 'r', encoding='utf-8-sig') as f:
            data = json.load(f)
            print(f"成功加载文件: {file_path}")  # 调试信息
            return count_polygons(data)
    except ValueError:  # 替换 json.JSONDecodeError
        print(f"错误：文件 {file_path} 不是有效的JSON")
        return 0
    except Exception as e:
        print(f"处理文件 {file_path} 时出错: {str(e)}")
        return 0


def count_polygons_in_folder(folder_path: str) -> int:
    """
    统计文件夹中所有 JSON 文件的多边形框总数
    返回总数量并打印每个文件的结果
    """
    total_polygons = 0
    if not os.path.isdir(folder_path):
        print(f"错误：{folder_path} 不是有效目录")
        return 0

    print(f"\n开始扫描目录: {folder_path}")
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.json'):
                file_path = os.path.join(root, file)
                polygons = process_json_file(file_path)
                print(f"  {file_path}: 发现 {polygons} 个多边形框")
                total_polygons += polygons

    print(f"\n所有 JSON 文件中共发现 {total_polygons} 个多边形框")
    return total_polygons


# 使用示例
if __name__ == "__main__":
    print("多边形框统计工具")
    print("=" * 40)
    folder_path = input("请输入包含JSON文件的文件夹路径: ").strip()
    count_polygons_in_folder(folder_path)