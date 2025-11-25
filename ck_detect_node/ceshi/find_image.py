# import os
#
#
# def find_images_without_txt(image_folder, txt_extension='.txt'):
#     """
#     查找没有对应TXT文件的图片
#
#     参数:
#         image_folder: 图片文件夹路径
#         txt_extension: TXT文件扩展名，默认为'.txt'
#
#     返回:
#         没有对应TXT文件的图片列表
#     """
#     # 支持的图片扩展名
#     image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff']
#
#     # 获取所有图片文件和TXT文件
#     all_files = os.listdir(image_folder)
#     image_files = [f for f in all_files if os.path.splitext(f)[1].lower() in image_extensions]
#     txt_files = [f for f in all_files if f.endswith(txt_extension)]
#
#     # 创建TXT文件名的集合（不带扩展名）
#     txt_basenames = {os.path.splitext(f)[0] for f in txt_files}
#
#     # 查找没有对应TXT文件的图片
#     missing_txt_images = []
#     for img in image_files:
#         img_basename = os.path.splitext(img)[0]
#         if img_basename not in txt_basenames:
#             missing_txt_images.append(img)
#
#     return missing_txt_images
#
#
# if __name__ == "__main__":
#     # 使用示例
#     folder_path = input("请输入图片文件夹路径: ").strip()
#
#     if not os.path.isdir(folder_path):
#         print("错误: 指定的路径不是有效的文件夹")
#     else:
#         result = find_images_without_txt(folder_path)
#
#         if not result:
#             print("所有图片都有对应的TXT文件")
#         else:
#             print("以下图片没有对应的TXT文件:")
#             for img in result:
#                 print(img)
#
#             print(f"\n总计: {len(result)}个图片没有对应的TXT文件")


# txt---------------------------------------------------------------------------------------------------------------------
# import os
#
#
# def find_and_delete_images_without_txt(image_folder, txt_extension='.txt', delete_files=False):
#     """
#     查找并可选地删除没有对应TXT文件的图片
#
#     参数:
#         image_folder: 图片文件夹路径
#         txt_extension: TXT文件扩展名，默认为'.txt'
#         delete_files: 是否删除无对应TXT的图片，默认为False
#
#     返回:
#         没有对应TXT文件的图片列表
#     """
#     # 支持的图片扩展名
#     image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff']
#
#     # 获取所有图片文件和TXT文件
#     all_files = os.listdir(image_folder)
#     image_files = [f for f in all_files if os.path.splitext(f)[1].lower() in image_extensions]
#     txt_files = [f for f in all_files if f.endswith(txt_extension)]
#
#     # 创建TXT文件名的集合（不带扩展名）
#     txt_basenames = {os.path.splitext(f)[0] for f in txt_files}
#
#     # 查找没有对应TXT文件的图片
#     missing_txt_images = []
#     deleted_images = []
#
#     for img in image_files:
#         img_basename = os.path.splitext(img)[0]
#         if img_basename not in txt_basenames:
#             missing_txt_images.append(img)
#             if delete_files:
#                 try:
#                     os.remove(os.path.join(image_folder, img))
#                     deleted_images.append(img)
#                 except Exception as e:
#                     print(f"删除 {img} 失败: {str(e)}")
#
#     return {
#         'missing': missing_txt_images,
#         'deleted': deleted_images if delete_files else None
#     }
#
#
# if __name__ == "__main__":
#     # 使用示例
#     folder_path = input("请输入图片文件夹路径: ").strip()
#
#     if not os.path.isdir(folder_path):
#         print("错误: 指定的路径不是有效的文件夹")
#     else:
#         # 先仅查找不删除
#         result = find_and_delete_images_without_txt(folder_path)
#
#         if not result['missing']:
#             print("所有图片都有对应的TXT文件")
#         else:
#             print("以下图片没有对应的TXT文件:")
#             for img in result['missing']:
#                 print(img)
#             print(f"\n总计: {len(result['missing'])}个图片没有对应的TXT文件")
#
#             # 询问用户是否要删除
#             confirm = input("\n是否要删除这些图片？(y/n): ").strip().lower()
#             if confirm == 'y':
#                 delete_result = find_and_delete_images_without_txt(folder_path, delete_files=True)
#                 print(f"\n已删除 {len(delete_result['deleted'])} 个图片:")
#                 for img in delete_result['deleted']:
#                     print(img)
#             else:
#                 print("取消删除操作")


# -------------------------------------------------------------------------------------------------------------------------xml
import os

def find_and_delete_images_without_xml(image_folder, xml_extension='.xml', delete_files=False):
    """
    查找并可选地删除没有对应XML文件的图片

    参数:
        image_folder: 图片文件夹路径
        xml_extension: XML文件扩展名，默认为'.xml'
        delete_files: 是否删除无对应XML的图片，默认为False

    返回:
        没有对应XML文件的图片列表
    """
    # 支持的图片扩展名
    image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff']

    # 获取所有图片文件和XML文件
    all_files = os.listdir(image_folder)
    image_files = [f for f in all_files if os.path.splitext(f)[1].lower() in image_extensions]
    xml_files = [f for f in all_files if f.endswith(xml_extension)]

    # 创建XML文件名的集合（不带扩展名）
    xml_basenames = {os.path.splitext(f)[0] for f in xml_files}

    # 查找没有对应XML文件的图片
    missing_xml_images = []
    deleted_images = []

    for img in image_files:
        img_basename = os.path.splitext(img)[0]
        if img_basename not in xml_basenames:
            missing_xml_images.append(img)
            if delete_files:
                try:
                    os.remove(os.path.join(image_folder, img))
                    deleted_images.append(img)
                except Exception as e:
                    print(f"删除 {img} 失败: {str(e)}")

    return {
        'missing': missing_xml_images,
        'deleted': deleted_images if delete_files else None
    }


if __name__ == "__main__":
    # 使用示例
    folder_path = input("请输入图片文件夹路径: ").strip()

    if not os.path.isdir(folder_path):
        print("错误: 指定的路径不是有效的文件夹")
    else:
        # 先仅查找不删除
        result = find_and_delete_images_without_xml(folder_path)

        if not result['missing']:
            print("所有图片都有对应的XML文件")
        else:
            print("以下图片没有对应的XML文件:")
            for img in result['missing']:
                print(img)
            print(f"\n总计: {len(result['missing'])}个图片没有对应的XML文件")

            # 询问用户是否要删除
            confirm = input("\n是否要删除这些图片？(y/n): ").strip().lower()
            if confirm == 'y':
                delete_result = find_and_delete_images_without_xml(folder_path, delete_files=True)
                print(f"\n已删除 {len(delete_result['deleted'])} 个图片:")
                for img in delete_result['deleted']:
                    print(img)
            else:
                print("取消删除操作")