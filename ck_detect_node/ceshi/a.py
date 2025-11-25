import cv2
import os
import numpy as np
from tqdm import tqdm  # 进度条支持
import matplotlib.pyplot as plt  # 可视化调试


def is_gray_image(img, gray_threshold=0.9, contrast_threshold=30):
    """
    判断是否为无效灰色图片（低对比度或灰度图）
    参数:
        img: numpy数组格式的图片(BGR)
        gray_threshold: 灰度判定阈值(0-1, 越高要求越严格)
        contrast_threshold: 对比度阈值(0-255, 越低要求越严格)
    """
    # 转换为HSV色彩空间
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # 方法1：检查饱和度(S通道) - 低饱和度可能是灰度图
    saturation = hsv[:, :, 1]
    avg_saturation = np.mean(saturation)

    # 方法2：检查明度差异 - 低对比度图片
    brightness = hsv[:, :, 2]
    contrast = np.max(brightness) - np.min(brightness)

    # 方法3：检查RGB三通道相似度
    b, g, r = cv2.split(img)
    rgb_similarity = np.mean(np.abs(b - g)) + np.mean(np.abs(g - r)) + np.mean(np.abs(r - b))
    rgb_similarity /= 3 * 255  # 归一化到0-1

    # 综合判断
    is_gray = (avg_saturation < 20) or (rgb_similarity > gray_threshold) or (contrast < contrast_threshold)

    # 调试信息（可选）
    debug_info = {
        'avg_saturation': avg_saturation,
        'contrast': contrast,
        'rgb_similarity': rgb_similarity,
        'is_gray': is_gray
    }

    return is_gray, debug_info


def visualize_detection(img, debug_info):
    """可视化检测结果（调试用）"""
    plt.figure(figsize=(12, 6))

    # 原始图片
    plt.subplot(1, 3, 1)
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title("Original")

    # 饱和度通道
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    plt.subplot(1, 3, 2)
    plt.imshow(hsv[:, :, 1], cmap='gray')
    plt.title(f"Saturation\nAvg={debug_info['avg_saturation']:.1f}")

    # 明度直方图
    plt.subplot(1, 3, 3)
    plt.hist(hsv[:, :, 2].ravel(), 256, [0, 256])
    plt.title(f"Contrast={debug_info['contrast']:.1f}")

    plt.suptitle(f"RGB Similarity: {debug_info['rgb_similarity']:.2f}\nIs Gray: {debug_info['is_gray']}")
    plt.show()


def delete_gray_images(folder_path, move_to_folder=None, visualize=False):
    """
    删除/移动灰色图片
    参数:
        folder_path: 图片文件夹路径
        move_to_folder: 移动目标文件夹(None则直接删除)
        visualize: 是否显示检测过程(调试用)
    """
    if move_to_folder and not os.path.exists(move_to_folder):
        os.makedirs(move_to_folder)

    deleted_count = 0
    img_formats = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff')
    files = [f for f in os.listdir(folder_path) if f.lower().endswith(img_formats)]

    print(f"开始检测灰色图片，共{len(files)}张需要检查...")

    for filename in tqdm(files, desc="处理进度"):
        filepath = os.path.join(folder_path, filename)

        try:
            img = cv2.imread(filepath)
            if img is None:
                continue

            is_gray, debug_info = is_gray_image(img)

            if visualize:
                visualize_detection(img, debug_info)

            if is_gray:
                if move_to_folder:
                    new_path = os.path.join(move_to_folder, filename)
                    os.rename(filepath, new_path)
                else:
                    os.remove(filepath)
                deleted_count += 1
        except Exception as e:
            print(f"处理 {filename} 时出错: {str(e)}")

    print(f"\n完成！共处理 {deleted_count} 张灰色图片")
    print(f"保留的有效图片: {len(files) - deleted_count} 张")


# 使用示例
if __name__ == "__main__":
    image_folder = r"C:\Users\小房\Desktop\离岗数据集2\离岗数据集\东梁煤矿-地面调度室-01_20250515142444\jpg"  # 替换为实际路径
    trash_folder = r"C:\Users\小房\Desktop\离岗数据集2\离岗数据集\东梁煤矿-地面调度室-01_20250515142444\新建文件夹"  # 灰色图片回收目录

    # 方式1：直接删除（谨慎使用）
    # delete_gray_images(image_folder)

    # 方式2：移动到回收文件夹（推荐）
    delete_gray_images(image_folder, move_to_folder=trash_folder)

    # 方式3：调试模式（显示检测过程）
    # delete_gray_images(image_folder, visualize=True)