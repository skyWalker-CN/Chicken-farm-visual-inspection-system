import os


def find_txt_without_images(txt_folder, image_extensions=None):
    """
    查找没有对应图片的TXT文件

    参数:
        txt_folder: 包含TXT文件的文件夹路径
        image_extensions: 支持的图片扩展名列表

    返回:
        没有对应图片的TXT文件列表
    """
    if image_extensions is None:
        image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff']

    # 获取所有文件和文件夹
    all_files = os.listdir(txt_folder)

    # 分离TXT文件和其他文件
    txt_files = [f for f in all_files if f.lower().endswith('.txt')]
    other_files = [f for f in all_files if not f.lower().endswith('.txt')]

    # 创建图片文件基本名集合（不带扩展名）
    image_basenames = set()
    for f in other_files:
        basename, ext = os.path.splitext(f)
        if ext.lower() in image_extensions:
            image_basenames.add(basename)

    # 查找没有对应图片的TXT文件
    orphan_txt_files = []
    for txt in txt_files:
        txt_basename = os.path.splitext(txt)[0]
        if txt_basename not in image_basenames:
            orphan_txt_files.append(txt)

    return orphan_txt_files


if __name__ == "__main__":
    # 使用示例
    folder_path = input("请输入包含TXT文件的文件夹路径: ").strip()

    if not os.path.isdir(folder_path):
        print("错误: 指定的路径不是有效的文件夹")
    else:
        result = find_txt_without_images(folder_path)

        if not result:
            print("所有TXT文件都有对应的图片")
        else:
            print("以下TXT文件没有对应的图片:")
            for txt in result:
                print(txt)

            print(f"\n总计: {len(result)}个TXT文件没有对应的图片")