#!/usr/bin/env python3
# -*- coding:utf-8 -*-

import cv2
import torch
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from yolov5.models.experimental import attempt_load
from yolov5.utils.general import non_max_suppression
import time
import threading
import csv
import numpy as np

# 创建一个空数组以存储目标检测框的个数
box_count_array = []
# 创建主窗口
root = tk.Tk()
root.title("YOLOv5 实时对象检测")

# 设置主窗口大小
root.geometry("1421x800")  # 增加高度以容纳两个表格

# 创建一个Frame来包含视频和图片
frame = ttk.Frame(root)
frame.pack()

# 创建Label来显示视频数据
video_label = tk.Label(frame, width=540, height=480, bg="black")
video_label.pack(side="left", padx=10)

# 创建一个Label用于显示抽取的图片
image_label = ttk.Label(frame)
image_label.pack(side="right", padx=20, pady=20)

# 创建开始按钮
start_button = ttk.Button(root, text="开始监控")
start_button.place(x=0, y=10)

# 创建停止按钮
stop_button = ttk.Button(root, text="停止监控", state=tk.DISABLED)
stop_button.place(x=0, y=100)

# 创建查看历史按钮
def view_history():
    # 在此处添加代码以跳转到历史监控数据页面
    root.withdraw()

    history_window = tk.Tk()
    history_window.title("历史监控数据")

    history_label = ttk.Label(history_window, text="这里显示历史监控数据")
    history_label.pack(pady=20)

    def return_to_main():
        history_window.destroy()
        root.deiconify()

    return_button = ttk.Button(history_window, text="返回主窗口", command=return_to_main)
    return_button.pack()


view_history_button = ttk.Button(root, text="查看历史数据", command=view_history)
view_history_button.place(x=0, y=178)

# 创建一个上方标签
label = ttk.Label(root, text="")
label.pack(pady=20)

# 创建第一个Treeview组件
tree1 = ttk.Treeview(root, columns=[""] + [f"{i + 1}" for i in range(50)], show="headings")

# 设置每列的标题
for i in range(50):
    tree1.heading(f"{i + 1}", text=f"{i + 1}")

    # 设置每列的宽度
    for j in range(50):  # 包括行标题列
        tree1.column(f"{j + 1}", width=24)

# 添加数据到表格，包括行标题和列标题
data1 = [
    ["A"] + ["0"] * 50,
    ["B"] + ["0"] * 50,
    ["C"] + ["0"] * 50,
    ["D"] + ["0"] * 50,
]

for row in data1:
    tree1.insert("", "end", values=row)

# 创建一个垂直滚动条
vsb1 = ttk.Scrollbar(root, orient="vertical", command=tree1.yview)
tree1.configure(yscrollcommand=vsb1.set)
vsb1.pack(side="right", fill="y")

# 创建一个水平滚动条
hsb1 = ttk.Scrollbar(root, orient="horizontal", command=tree1.xview)
tree1.configure(xscrollcommand=hsb1.set)
hsb1.pack(side="bottom", fill="x")

# 将第一个Treeview放置到窗口中
tree1.pack()
tree1.place(x=10, y=500)

# 创建第二个Treeview组件
tree2 = ttk.Treeview(root, columns=[""] + [f"{i + 1}" for i in range(50)], show="headings")

tree1.heading("0",text="鸡的数量")
tree2.heading("0",text="鸡蛋的数量")
# 设置每列的标题
for i in range(50):
    tree2.heading(f"{i + 1}", text=f"{i + 1}")

    # 设置每列的宽度
    for j in range(50):  # 包括行标题列
        tree2.column(f"{j + 1}", width=24)

# 添加数据到表格，包括行标题和列标题
data2 = [
    ["A"] + ["0"] * 50,
    ["B"] + ["0"] * 50,
    ["C"] + ["0"] * 50,
    ["D"] + ["0"] * 50,
]

for row in data2:
    tree2.insert("", "end", values=row)

# 创建一个垂直滚动条
vsb2 = ttk.Scrollbar(root, orient="vertical", command=tree2.yview)
tree2.configure(yscrollcommand=vsb2.set)
vsb2.pack(side="right", fill="y")

# 创建一个水平滚动条
hsb2 = ttk.Scrollbar(root, orient="horizontal", command=tree2.xview)
tree2.configure(xscrollcommand=hsb2.set)
hsb2.pack(side="bottom", fill="x")

# 将第二个Treeview放置到窗口中
tree2.pack()
tree2.place(x=10, y=630)  # 调整y坐标以避免与第一个表格重叠

# 初始化USB摄像头
# cap  = cv2.VideoCapture(0)

# 修改视频文件的路径
# video_file_path = '/home/sbiao/Chicken/yolov5-ceshi/2.mp4'
video_file_path = 'C:\\Users\小房\Desktop/1.mp4'
# video_file_path = 'C:\\Users\小房\Desktop\\2.jpg'
# cap = cv2.VideoCapture(video_file_path)
#video_stream_url = 'rtsp://admin:qwer123456@192.168.43.228:554/stream1'
cap = cv2.VideoCapture(video_file_path)

# 检查视频流是否已经打开
if not cap.isOpened():
    print("Error: Unable to open network camera stream.")
else:
    print("Network camera stream opened successfully.")


# 定义伽马校正函数
# def adjust_gamma(image, gamma=1.0):
#     invGamma = 1.0 / gamma
#     table = np.array([((i / 255.0) ** invGamma) * 255 for i in np.arange(0, 256)]).astype("uint8")
#     return cv2.LUT(image, table)


# 准备YOLOv5模型
model1 = attempt_load("C:\yolov5-ceshi\yolov5-ceshi\yolov5-ceshijitou\\runs\\train\exp7\weights\\best.pt")  # 加载YOLOv5权重文件
model2 = attempt_load("C:\yolov5-ceshi\yolov5-ceshi\yolov5-ceshijitou\\runs\\train\\exp26\weights\\best.pt")  # 加载YOLOv5权重文件

# PhotoImage全局变量
photo_image = None

# 计数器来跟踪插入的位置
row_position = 2
column_position = 2

# 在循环之外初始化变量来保存原始数据
original_data1 = [[""] * 51 for _ in range(50)]
original_data2 = [[""] * 51 for _ in range(50)]

# cap = cv2.VideoCapture(0)
# 用于线程同步的锁
lock = threading.Lock()



# 函数来处理开始按钮点击事件
def start_monitor():
    global cap, db, cursor  # 将cap设置为全局变量

    # 重新初始化cap对象
    cap = cv2.VideoCapture(video_file_path)

    start_button.config(state=tk.DISABLED)
    stop_button.config(state=tk.NORMAL)
    view_history_button.config(state=tk.DISABLED)

    last_capture_time = 0
    last_insert_time = 0  # 上次插入数据的时间
    current_row1 = 1  # 初始化第一个表格的行位置为第二行
    current_column1 = 2  # 初始化第一个表格的列位置为第二列
    current_row2 = 1  # 初始化第二个表格的行位置为第二行
    current_column2 = 2  # 初始化第二个表格的列位置为第二列

    # 用于跟踪每一行的最大边界框数量
    max_box_count_1 = [0] * 50
    max_box_count_2 = [0] * 50

    # 创建Label来显示坐标信息
    coordinates_label = ttk.Label(root, text="")
    coordinates_label.pack(pady=20)

    # 在while循环之前定义鸡笼的左上角和右下角坐标
    fixed_offset_down = 190  # 向下偏移量为50像素
    cage_width = 330
    cage_height = 220

    # 实际宽度和高度（单位：cm）
    actual_width = 180
    actual_height = 150

    # 数字的实际宽度(单位：cm)
    num_actual_width = 20

    # 数字与鸡笼在x轴和y轴上的实际偏差(单位：cm)
    actual_x_offset = 80
    actual_y_offset = 10

    cage_top_left = None
    cage_bottom_right = None

    # 读取CSV文件
    csv_file_path = '/yolov5-ceshi/yolov5-ceshijitou/ceshi/测试.csv'

    # 创建一个字典来存储笼子信息
    cage_number_info = {}

    # 用于跟踪上一次检测到的笼号
    last_detected_cage_number = None

    # 在全局范围内定义数字与表格列索引的映射关系的字典
    number_to_column = {}

    # 生成数字与列索引的映射关系
    for i in range(1, 71):
        number_to_column[i] = i + 1

    # 定义一个字典来存储每个笼子中第一次检测到的数量
    first_detection_counts = {}

    while True:
        ret, frame = cap.read()
        if ret:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame = cv2.resize(frame, (540, 480))  # 调整帧大小以适应Label尺寸
            image = Image.fromarray(frame)
            global photo_image
            photo = ImageTk.PhotoImage(image=image)
            video_label.config(image=photo)
            video_label.photo = photo

            current_time = time.time()

            # # 应用伽马校正前需要将图像转换回BGR格式
            # frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
            # gamma_corrected = adjust_gamma(frame_bgr, gamma=2.0)
            #
            # # 再次将图像转换回RGB格式以便在Tkinter中显示
            # gamma_corrected_rgb = cv2.cvtColor(gamma_corrected, cv2.COLOR_BGR2RGB)

            # # 在这里进行YOLOv5目标检测
            # # 将帧传递给模型进行检测
            # results1 = model1(gamma_corrected_rgb)
            # results2 = model2(gamma_corrected_rgb)


            if current_time - last_capture_time >=  0.8:
                # global photo_image
                # photo = ImageTk.PhotoImage(image=image)
                # video_label.config(image=photo)
                # video_label.photo = photo

                # last_capture_time = time.time()

                frame_tensor = torch.from_numpy(frame).permute(2, 0, 1).float() / 255.0
                
                # 对第一个模型进行目标检测
                detections1 = model1(frame_tensor.unsqueeze(0))
                detections1 = non_max_suppression(detections1[0], conf_thres=0.1, iou_thres=0.3)

                # 对第二个模型进行目标检测
                detections2 = model2(frame_tensor.unsqueeze(0))
                detections2 = non_max_suppression(detections2[0], conf_thres=0.1, iou_thres=0.5)
                # 更新 detections1 和 detections2
                # detections1 = results1.xyxy[0]
                # detections2 = results2.xyxy[0]

                # if detections1 is not None and len(detections1) > 0:
                #     detection = detections1[0]

                #     # 初始化类别为0和1的边界框个数
                #     count_class_0 = 0
                #     count_class_1 = 0

                #     # 在循环之前初始化变量来保存相对坐标
                #     relative_chicken_coordinates = []

                #     for det in detection:
                #         xyxy = det[:4]
                #         conf = det[4]
                #         cls = int(det[5])

                #         if cls == 0:
                #             labels = f'ck: {conf:.2f}'  # 如果类别为0，显示为 "ck"
                #             cv2.rectangle(frame, (int(xyxy[0]), int(xyxy[1])), (int(xyxy[2]), int(xyxy[3])),(0, 255, 0), 2)
                #             cv2.putText(frame, labels, (int(xyxy[0]), int(xyxy[1]) - 10),cv2.FONT_HERSHEY_SIMPLEX,0.5, (0, 255, 0), 2)
                #             count_class_0 += 1

                #             # 鸡的数量
                #             current_row_item = tree1.get_children()[current_row1 - 1]
                #             current_values = tree1.item(current_row_item, 'values')
                #             new_values = list(current_values)  # 创建一个新列表，复制当前值
                #             c_count = int(new_values[1])
                #             if count_class_0 > c_count:
                #                 new_values[1] = [count_class_0]  # 更新对应列的值，注意这里使用的是切片替换
                #             tree1.item(current_row_item, values=new_values)  # 使用new_values更新表格中当前行的值
                #                         #current_column1 += 1  # 更新列位置

                #             # 检查鸡的坐标是否在鸡笼内，然后绘制边界框
                #             # if cage_top_left is not None and cage_bottom_right is not None:
                #             #     if cage_top_left[0] < xyxy[0] < cage_bottom_right[0] and \
                #             #             cage_top_left[1] < xyxy[1] < cage_bottom_right[1]:
                #             #         cv2.rectangle(frame, (int(xyxy[0]), int(xyxy[1])), (int(xyxy[2]), int(xyxy[3])),
                #             #                       (0, 255, 0), 2)
                #             #         cv2.putText(frame, labels, (int(xyxy[0]), int(xyxy[1]) - 10),
                #             #                     cv2.FONT_HERSHEY_SIMPLEX,
                #             #                     0.5, (0, 255, 0), 2)

                #             #         count_class_0 += 1
                #                     # 更新最大边界框数量
                #                     # max_box_count_1[current_row1 - 1] = max(count_class_0,
                #                     #                                         max_box_count_1[current_row1 - 1])

                #         elif cls == 1:
                #             labels = f'egg: {conf:.2f}'  # 如果类别不是0，显示为 "egg"

                #             cv2.rectangle(frame, (int(xyxy[0]), int(xyxy[1])), (int(xyxy[2]), int(xyxy[3])),(0, 255, 0), 2)
                #             cv2.putText(frame, labels, (int(xyxy[0]), int(xyxy[1]) - 10),cv2.FONT_HERSHEY_SIMPLEX,0.5, (0, 255, 0), 2)
                #             count_class_1 += 1

                #             current_row_item = tree2.get_children()[current_row1 - 1]
                #             current_values = tree2.item(current_row_item, 'values')
                #             new_values = list(current_values)  # 创建一个新列表，复制当前值
                #             c_count = int(new_values[1])
                #             if count_class_0 > c_count:
                #                 new_values[1] = [count_class_1]  # 更新对应列的值，注意这里使用的是切片替换
                #             tree2.item(current_row_item, values=new_values)  # 使用new_values更新表格中当前行的值

                #             # 检查蛋的坐标是否在鸡笼内，然后绘制边界框
                #             # if cage_top_left is not None and cage_bottom_right is not None:
                #             #     if cage_top_left[0] < xyxy[0] < cage_bottom_right[0] and \
                #             #             cage_top_left[1] < xyxy[1] < cage_bottom_right[1]:
                #             #         cv2.rectangle(frame, (int(xyxy[0]), int(xyxy[1])), (int(xyxy[2]), int(xyxy[3])),
                #             #                       (0, 255, 0), 2)
                #             #         cv2.putText(frame, labels, (int(xyxy[0]), int(xyxy[1]) - 10),
                #             #                     cv2.FONT_HERSHEY_SIMPLEX,
                #             #                     0.5, (0, 255, 0), 2)

                #             #         count_class_1 += 1
                #                     # 更新最大边界框数量
                #                     # max_box_count_2[current_row2 - 1] = max(count_class_1,max_box_count_2[current_row2 - 1])

                if detections2 is not None and len(detections2) > 0:
                    count_class_0 = 0
                    count_class_1 = 0
                    for det in detections2[0]:
                        # print(123)
                        xyxy = det[:4]
                        conf = det[4]
                        cls = int(det[5]) + 1

                        interested_classes = [1, 2, 19, 3, 0, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69]
                        if cls in interested_classes:  # 假设第二个模型的数字类别为2
                            label = f'number: {cls} ({conf:.2f})'  # 如果类别为2，显示为 "number"

                            # 输出左上角和右下角坐标
                            # print(f"Number {cls - 1} Coordinates: ({int(xyxy[0])}, {int(xyxy[1])}) - ({int(xyxy[2])}, {int(xyxy[3])})")
                            # print(f"Number {cls + 1} Coordinates: ")

                            # 计算鸡笼的左上角和右下角坐标，考虑宽度、高度和固定向下偏移量
                            # 在全局变量中定义固定向下偏移量、鸡笼的高度和宽度
                            # print(xyxy[0],xyxy[1],xyxy[2],xyxy[3])
                            rela = num_actual_width / (int(xyxy[2]) - int(xyxy[0]))
                            # print(rela)

                            pixel_x_offset = int(actual_x_offset / rela)
                            pixel_y_offset = int(actual_y_offset / rela)

                            pixel_width = int(actual_width / rela)
                            pixel_height = int(actual_height / rela)

                            # cage_top_left = (int(xyxy[0]) - cage_width // 2, int(xyxy[1]) + fixed_offset_down)
                            # cage_bottom_right = (int(xyxy[2]) + cage_width // 2, int(xyxy[3]) + fixed_offset_down + cage_height)
                            cage_top_left = (int(xyxy[0]) - pixel_x_offset,int(xyxy[3]) + pixel_y_offset)
                            cage_bottom_right = (int(xyxy[0]) - pixel_x_offset + pixel_width,int(xyxy[3]) + pixel_y_offset + pixel_height)

                            # print(cage_top_left)
                            # print(cage_bottom_right)

                            # 绘制鸡笼边界框
                            cv2.rectangle(frame, (cage_top_left[0], cage_top_left[1]),(cage_bottom_right[0], cage_bottom_right[1]), (255, 0, 0), 2)

                            # 处理检测到的鸡和蛋
                            if detections1 is not None and len(detections1) > 0:
                                for det1 in detections1[0]:
                                    xyxy1 = det1[:4]
                                    conf1 = det1[4]
                                    cls1 = int(det1[5])

                                    middle_x = xyxy1[0] + (xyxy1[2] - xyxy1[0]) / 2 - 5
                                    middle_y = xyxy1[1] + (xyxy1[3] - xyxy1[1]) / 2 - 10
                                    if cls1 == 0:  # 鸡
                                        if cage_top_left[0] < middle_x < cage_bottom_right[0] and cage_top_left[1] < \
                                                middle_y < cage_bottom_right[1]:
                                        # label1 = f'ck: {conf1:.2f}'
                                        # cv2.rectangle(frame, (int(xyxy1[0]), int(xyxy1[1])),
                                        #                 (int(xyxy1[2]), int(xyxy1[3])), (0, 255, 0), 2)
                                        # cv2.putText(frame, label1, (int(xyxy1[0]), int(xyxy1[1]) - 10),
                                        #             cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                                        # count_class_0 += 1
                                            label1 = f'ck: {conf1:.2f}'
                                            cv2.rectangle(frame, (int(xyxy1[0]), int(xyxy1[1])),
                                                            (int(xyxy1[2]), int(xyxy1[3])), (0, 255, 0), 2)
                                            cv2.putText(frame, label1, (int(xyxy1[0]), int(xyxy1[1]) - 10),
                                                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                                            count_class_0 += 1

                                    elif cls1 == 1:  # 蛋
                                        if cage_top_left[0] < middle_x < cage_bottom_right[0] and cage_top_left[1] < \
                                                middle_y < cage_bottom_right[1]:
                                        # label1 = f'egg: {conf1:.2f}'
                                        # cv2.rectangle(frame, (int(xyxy1[0]), int(xyxy1[1])),
                                        #                 (int(xyxy1[2]), int(xyxy1[3])), (0, 255, 0), 2)
                                        # cv2.putText(frame, label1, (int(xyxy1[0]), int(xyxy1[1]) - 10),
                                        #             cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                                        # count_class_1 += 1
                                            label1 = f'egg: {conf1:.2f}'
                                            cv2.rectangle(frame, (int(xyxy1[0]), int(xyxy1[1])),
                                                            (int(xyxy1[2]), int(xyxy1[3])), (0, 255, 0), 2)
                                            cv2.putText(frame, label1, (int(xyxy1[0]), int(xyxy1[1]) - 10),
                                                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                                            count_class_1 += 1

                            # 利用提取到的cls作为笼号确定鸡笼坐标
                            coop_number = cls

                            # 打印输出符合格式的鸡笼坐标信息
                            # print(f"Cage Coordinates in coop {coop_number - 1}: Top Left - {cage_top_left}, Bottom Right - {cage_bottom_right}")
                            # print(f"Cage Coordinates in coop {coop_number + 1}: ")


                            # 绘制边界框
                            cv2.rectangle(frame, (int(xyxy[0]), int(xyxy[1])), (int(xyxy[2]), int(xyxy[3])),(0, 255, 0), 2)

                            # 显示类别标签和置信度
                            cv2.putText(frame, label, (int(xyxy[0]), int(xyxy[1]) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5,(0, 255, 0), 2)

                            # 在检测到的物体中查找笼号
                            def get_detected_cage_number(detections):
                                if detections is not None and len(detections) > 0:
                                    for det in detections[0]:
                                        cls = int(det[5]) + 1
                                        print("get_num_cls:",cls)
                                        return cls  # 返回检测到的类别，即笼号
                                return None

                            # 打开CSV文件
                            # with open(csv_file_path, 'r') as csvfile:
                            #     # 创建CSV读取器
                            #     csv_reader = csv.DictReader(csvfile)

                            #     # 检查目标笼号是否在CSV文件中
                            #     if 'cage_number' not in csv_reader.fieldnames:
                            #         print("CSV file does not contain 'cage_number' column.")
                            #     else:
                            #         # 遍历CSV文件的每一行
                            #         for row in csv_reader:
                            #             # 获取检测到的笼号
                            #             detected_cage_number = get_detected_cage_number(detections2)

                            #             # 检查是否找到目标笼号
                            #             if detected_cage_number is not None and row['cage_number'] == str(
                            #                     detected_cage_number):
                            #                 # 获取左上角和右下角坐标
                            #                 top_left_x = float(row['top_left_x'])
                            #                 top_left_y = float(row['top_left_y'])
                            #                 bottom_right_x = float(row['bottom_right_x'])
                            #                 bottom_right_y = float(row['bottom_right_y'])

                            #                 # 存储笼号信息
                            #                 cage_number_info['top_left'] = (top_left_x, top_left_y)
                            #                 cage_number_info['bottom_right'] = (bottom_right_x, bottom_right_y)

                            #                 # 获取检测到的笼号坐标
                            #                 detected_cage_top_left = (top_left_x, top_left_y)
                            #                 detected_cage_bottom_right = (bottom_right_x, bottom_right_y)

                            #                 # 计算估计的鸡笼左上角坐标
                            #                 estimated_cage_top_left = ((detected_cage_top_left[0] - actual_width // 2) + 10,
                            #                                            detected_cage_top_left[1] - actual_height - fixed_offset_down)

                            #                 # 计算估计的鸡笼右下角坐标
                            #                 estimated_cage_bottom_right = ((detected_cage_bottom_right[0] + actual_width // 2) - 10,
                            #                                               detected_cage_top_left[1] - fixed_offset_down)
                            #                 print("Top Left:", estimated_cage_top_left)
                            #                 print("Bottom Right:", estimated_cage_bottom_right)
                            #                 break  # 找到目标笼号后可以提前结束循环

                            # # 打印获取到的笼号信息
                            # if 'top_left' in cage_number_info and 'bottom_right' in cage_number_info:
                            #     # print(f"Coordinates for detected cage {get_detected_cage_number}:")
                            #     print(f"Top Left: {cage_number_info['top_left']}")
                            #     print(f"Bottom Right: {cage_number_info['bottom_right']}")
                            # else:
                            #     print(f"Cage {get_detected_cage_number} not found in CSV file.")

                            # 检测到的笼号
                            detected_cage_number = get_detected_cage_number(detections2)

                            # if detected_cage_number is not None:
                            #     # 检查是否与上次检测到的笼号相同
                            #     if detected_cage_number != last_detected_cage_number:

                            #         # 存储当前检测到的笼号
                            #         last_detected_cage_number = detected_cage_number

                                    # 更新表格数据
                            cls = detected_cage_number
                            print("after cls:",cls)
                            if cls in range(1, 71):  # 假设数字范围为1到70
                                        # 获取当前行和列
                                current_row1 = 1  # 第二行
                                current_row2 = 1
                                current_column1 = cls   # 列号为数字
                                current_column2 = cls 
                                if current_column1 > 50:
                                    current_column1 = 50
                                if current_column2 > 50:
                                    current_column2 = 50

                                        # 鸡的数量
                                current_row_item = tree1.get_children()[current_row1 - 1]
                                current_values = tree1.item(current_row_item, 'values')
                                new_values = list(current_values)  # 创建一个新列表，复制当前值
                                c_count = int(new_values[current_column1])
                                if count_class_0 > c_count:
                                    new_values[current_column1] = [count_class_0]  # 更新对应列的值，注意这里使用的是切片替换
                                tree1.item(current_row_item, values=new_values)  # 使用new_values更新表格中当前行的值
                                        #current_column1 += 1  # 更新列位置

                                        # 蛋的数量
                                current_row_item = tree2.get_children()[current_row2 - 1]
                                current_values = tree2.item(current_row_item, 'values')
                                new_values = list(current_values)  # 创建一个新列表，复制当前值
                                e_count = int(new_values[current_column1])
                                if count_class_1 > e_count:
                                    new_values[current_column2] = [count_class_1]  # 更新对应列的值，注意这里使用的是切片替换
                                tree2.item(current_row_item, values=new_values)  # 使用new_values更新表格中当前行的值
                                        #current_column2 += 1  # 更新列位置

                                # root.update()

                    # 判断是否到达第二行的第 51 列，如果是，需要移到下一行
                    if current_column1 > 51:
                        current_row1 += 1
                        current_column1 = 2

                    if current_column2 > 51:
                        current_row2 += 1
                        current_column2 = 2

                frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                image = Image.fromarray(frame)
                photo_image = ImageTk.PhotoImage(image=image)
                image_label.config(image=photo_image)

                last_capture_time = time.time()


            root.update()

        else:
            break

# 函数来处理停止按钮点击事件
def stop_monitor():
    start_button.config(state=tk.NORMAL)
    stop_button.config(state=tk.DISABLED)
    view_history_button.config(state=tk.NORMAL)

    # 停止捕获视频
    cap.release()
    video_label.config(image="")
    image_label.config(image="")


    root.update()

# 绑定按钮点击事件
start_button.config(command=start_monitor)
stop_button.config(command=stop_monitor)

# 运行应用程序
root.mainloop()




