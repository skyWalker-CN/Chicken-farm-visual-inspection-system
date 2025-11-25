# #!/usr/bin/env python3
# # -*- coding:utf-8 -*-
#
# import cv2
# import torch
# import tkinter as tk
# import mysql.connector
# from tkinter import ttk
# from tkinter import messagebox
# from PIL import Image, ImageTk
# from yolov5.models.experimental import attempt_load
# from yolov5.utils.general import non_max_suppression
#
# class Detect_Chicken():
#     def __init__(self):
#         # 创建登陆GUI
#         self.login_root = tk.Tk()
#         self.login_root.title("智慧养鸡场监测系统")
#         self.login_root.geometry("400x200")
#
#         # 初始化用户名和密码
#         self.login_username = tk.StringVar()
#         self.login_password = tk.StringVar()
#
#         # 标题文字
#         title_label = tk.Label(self.login_root, text="智慧养鸡场监测系统", font=("Arial", 16))
#         title_label.place(x=100,y=30)
#
#         # 用户名和密码输入框
#         tk.Label(self.login_root, text="用户名:").place(x=100,y=80)
#         self.login_username_entry = tk.Entry(self.login_root, textvariable=self.login_username)
#         self.login_username_entry.place(x=150,y=80)
#
#         tk.Label(self.login_root, text="密码:").place(x=100,y=120)
#         self.login_password_entry = tk.Entry(self.login_root, textvariable=self.login_password, show="*")
#         self.login_password_entry.place(x=150,y=120)
#
#         # 修改密码标签
#         self.change_label = tk.Label(self.login_root,text="忘记密码?",fg="blue")
#         self.change_label.place(x=300,y=120)
#         self.change_label.bind("<Button-1>",self.change)
#
#         # 登陆和注册按钮
#         self.login_button = tk.Button(self.login_root, text="登陆", command=self.login)
#         self.login_button.place(x=130,y=150)
#
#         self.register_button = tk.Button(self.login_root, text="注册", command=self.register)
#         self.register_button.place(x=230,y=150)
#
#         # 连接数据库
#         self.db = mysql.connector.connect(
#             host = "localhost",
#             user = "root",
#             password = "123456",
#             database = "smart_chicken"
#         )
#         self.cursor = self.db.cursor()
#
#     def login(self):
#         # 登陆验证逻辑（这里只是示例)
#         username_input = self.login_username.get()
#         password_input = self.login_password.get()
#         if username_input == "" or password_input == "":
#             messagebox.showerror("登陆失败","登陆失败,用户名或密码不能为空!")
#         else:
#             sql = "select * from user where username = %s and password = %s"
#             values = (username_input,password_input)
#             self.cursor.execute(sql,values)
#             results = self.cursor.fetchall()
#             if len(results) != 0:
#                 messagebox.showinfo("登陆成功", "欢迎进入智慧养鸡场监测系统！")
#
#                 # 销毁登陆GUI
#                 self.login_root.destroy()
#
#                 # 创建监测GUI
#                 self.root = tk.Tk()
#                 self.root.title("智慧养鸡场监测系统")
#                 self.root.geometry("1421x800")
#
#                 # 创建框架，存储图片
#                 self.frame = ttk.Frame(self.root)
#                 self.frame.pack()
#
#                 # GUI封面图片地址
#                 self.image_path = "C:\yolov5-ceshi\yolov5-ceshi\yolov5-ceshijitou\images\img.png"
#
#                 # 监测视频地址
#                 self.video_path = "C:\\Users\小房\Desktop\\1.mp4"
#
#                 # self.video_stream_url = 'rtsp://admin:qwer123456@192.168.43.228:554/stream1'
#                 # self.cap = cv2.VideoCapture(self.video_stream_url)
#
#                 # 创建表格，存放鸡的数量
#                 self.tree1 = ttk.Treeview(self.root, columns=[""] + [f"{i + 1}" for i in range(50)], show="headings")
#                 self.data1 = [["A"] + ["0"] * 50,["B"] + ["0"] * 50,["C"] + ["0"] * 50,["D"] + ["0"] * 50]
#                 for i in range(50):
#                     self.tree1.heading(f"{i + 1}", text=f"{i + 1}")
#                 for j in range(50):
#                     self.tree1.column(f"{j + 1}", width=24)
#                 for row in self.data1:
#                     self.tree1.insert("", "end", values=row)
#                 self.tree1.heading("0",text="鸡的数量")
#                 self.tree1.pack()
#                 self.tree1.place(x=10, y=500)
#
#                 # 创建表格，存放鸡蛋的数量
#                 self.tree2 = ttk.Treeview(self.root, columns=[""] + [f"{i + 1}" for i in range(50)], show="headings")
#                 self.data2 = [["A"] + ["0"] * 50,["B"] + ["0"] * 50,["C"] + ["0"] * 50,["D"] + ["0"] * 50]
#                 for i in range(50):
#                     self.tree2.heading(f"{i + 1}", text=f"{i + 1}")
#                 for j in range(50):
#                     self.tree2.column(f"{j + 1}", width=24)
#                 for row in self.data2:
#                     self.tree2.insert("", "end", values=row)
#                 self.tree2.heading("0",text="鸡蛋的数量")
#                 self.tree2.pack()
#                 self.tree2.place(x=10, y=630)
#
#                 # 创建画板，存放视频流
#                 self.can1 = tk.Canvas(self.frame,height=480,width=540)
#
#                 # 创建画板，存放监测结果流
#                 self.can2 = tk.Canvas(self.frame,height=480,width=540)
#
#                 # 将封面的图片转换为tkinter可用的格式
#                 self.image = cv2.imread(self.image_path)
#                 self.image = cv2.resize(self.image, (1200,600))
#                 self.image = Image.fromarray(self.image)
#                 self.image = ImageTk.PhotoImage(image=self.image)
#
#                 # 创建标签，存放封面图片
#                 self.image_label = tk.Label(self.frame,width=1200,height=600)
#                 self.image_label.pack(side="left")
#                 self.image_label.config(image=self.image)
#                 self.image_label.photo = self.image
#
#                 # 创建开始监测按钮
#                 self.start_button = tk.Button(self.root, text="开始监控",command=self.start_monitor)
#                 self.start_button.place(x=0, y=10)
#
#                 # 创建停止监测按钮
#                 self.stop_button = tk.Button(self.root, text="停止监控",state=tk.DISABLED,command=self.stop_monitor)
#                 self.stop_button.place(x=0, y=100)
#
#                 # 打开摄像头
#                 self.cap = cv2.VideoCapture(self.video_path)
#
#                 # 加载目标检测模型
#                 self.model1 = attempt_load("C:\yolov5-ceshi\yolov5-ceshi\yolov5-ceshijitou\\runs\\train\exp7\weights\\best.pt")
#                 self.model2 = attempt_load("C:\yolov5-ceshi\yolov5-ceshi\yolov5-ceshijitou\\runs\\train\\exp26\weights\\best.pt")
#
#                 # 使用cuda加速模型检测
#                 #self.model1 = self.model1.cuda()
#                 #self.model2 = self.model2.cuda()
#
#                 # 鸡笼的实际宽度和高度
#                 self.actual_width = 180
#                 self.actual_height = 150
#
#                 # 数字的实际宽度
#                 self.num_actual_width = 20
#
#                 # 数字与鸡笼在x和y轴上的实际偏移误差
#                 self.actual_x_offset = 80
#                 self.actual_y_offset = 10
#             else:
#                 messagebox.showerror("登陆失败", "登陆失败,用户名或密码错误!")
#
#     def register(self):
#         self.login_root.destroy()
#
#         # 创建注册GUI
#         self.register_root = tk.Tk()
#         self.register_root.title("智慧养鸡场监测系统")
#         self.register_root.geometry("400x200")
#
#         # 初始化用户名和密码
#         self.register_username = tk.StringVar()
#         self.register_password = tk.StringVar()
#
#         # 标题文字
#         title_label = tk.Label(self.register_root, text="新用户注册", font=("Arial", 16))
#         title_label.place(x=160,y=30)
#
#         # 用户名和密码输入框
#         tk.Label(self.register_root, text="用户名:").place(x=100,y=80)
#         self.register_username_entry = tk.Entry(self.register_root, textvariable=self.register_username)
#         self.register_username_entry.place(x=150,y=80)
#
#         tk.Label(self.register_root, text="密码:").place(x=100,y=120)
#         self.register_password_entry = tk.Entry(self.register_root, textvariable=self.register_password, show="*")
#         self.register_password_entry.place(x=150,y=120)
#
#         # 注册按钮
#         self.register_user_button = tk.Button(self.register_root, text="确认注册", command=self.register_user)
#         self.register_user_button.place(x=180,y=150)
#
#     def register_user(self):
#         username = self.register_username.get()
#         password = self.register_password.get()
#         if username == "" or password == "":
#             messagebox.showerror("注册失败","注册失败,用户名或密码不能为空!")
#         else:
#             search_sql = "select * from user where username = %s"
#             search_values = (username,)
#             self.cursor.execute(search_sql,search_values)
#             search_results = self.cursor.fetchall()
#             if len(search_results) != 0:
#                 messagebox.showerror("注册失败","注册失败,用户名已存在!")
#             else:
#                 insert_sql = "insert into user (username,password) values (%s,%s)"
#                 insert_values = (username,password)
#                 self.cursor.execute(insert_sql,insert_values)
#                 self.db.commit()
#                 insert_results = self.cursor.rowcount
#                 if insert_results == 0:
#                     messagebox.showerror("注册失败","注册失败,请稍后再试!")
#                 else:
#                     messagebox.showinfo("注册成功","恭喜您,注册成功!")
#
#                 self.register_root.destroy()
#
#                 # 创建登陆GUI
#                 self.login_root = tk.Tk()
#                 self.login_root.title("智慧养鸡场监测系统")
#                 self.login_root.geometry("400x200")
#
#                 # 初始化用户名和密码
#                 self.login_username = tk.StringVar()
#                 self.login_password = tk.StringVar()
#
#                 # 标题文字
#                 title_label = tk.Label(self.login_root, text="智慧养鸡场监测系统", font=("Arial", 16))
#                 title_label.place(x=100,y=30)
#
#                 # 用户名和密码输入框
#                 tk.Label(self.login_root, text="用户名:").place(x=100,y=80)
#                 self.login_username_entry = tk.Entry(self.login_root, textvariable=self.login_username)
#                 self.login_username_entry.place(x=150,y=80)
#
#                 tk.Label(self.login_root, text="密码:").place(x=100,y=120)
#                 self.login_password_entry = tk.Entry(self.login_root, textvariable=self.login_password, show="*")
#                 self.login_password_entry.place(x=150,y=120)
#
#                 # 修改密码标签
#                 self.change_label = tk.Label(self.login_root,text="忘记密码?",fg="blue")
#                 self.change_label.place(x=300,y=120)
#                 self.change_label.bind("<Button-1>",self.change)
#
#                 # 登陆和注册按钮
#                 self.login_button = tk.Button(self.login_root, text="登陆", command=self.login)
#                 self.login_button.place(x=130,y=150)
#
#                 self.register_button = tk.Button(self.login_root, text="注册", command=self.register)
#                 self.register_button.place(x=230,y=150)
#
#     def change(self,event):
#         self.login_root.destroy()
#
#         # 创建注册GUI
#         self.change_root = tk.Tk()
#         self.change_root.title("智慧养鸡场监测系统")
#         self.change_root.geometry("400x200")
#
#         # 初始化用户名和密码
#         self.change_username = tk.StringVar()
#         self.change_password = tk.StringVar()
#         self.check_change_password = tk.StringVar()
#
#         # 标题文字
#         title_label = tk.Label(self.change_root, text="修改密码", font=("Arial", 16))
#         title_label.place(x=160,y=15)
#
#         # 用户名和密码输入框
#         tk.Label(self.change_root, text="用户名:").place(x=100,y=40)
#         self.change_username_entry = tk.Entry(self.change_root, textvariable=self.change_username)
#         self.change_username_entry.place(x=150,y=40)
#
#         tk.Label(self.change_root, text="新密码:").place(x=100,y=80)
#         self.change_password_entry = tk.Entry(self.change_root, textvariable=self.change_password, show="*")
#         self.change_password_entry.place(x=150,y=80)
#
#         tk.Label(self.change_root, text="确认新密码:").place(x=100,y=120)
#         self.check_change_password_entry = tk.Entry(self.change_root, textvariable=self.check_change_password, show="*")
#         self.check_change_password_entry.place(x=180,y=120)
#
#         # 登陆和注册按钮
#         self.change_user_button = tk.Button(self.change_root, text="修改密码", command=self.change_user)
#         self.change_user_button.place(x=150,y=150)
#
#     def change_user(self):
#         username = self.change_username.get()
#         password = self.change_password.get()
#         check_password = self.check_change_password.get()
#         if username == "" or password == "" or check_password == "":
#             messagebox.showerror("修改失败","修改失败,所填信息不能为空!")
#         else:
#             search_sql = "select * from user where username = %s"
#             search_values = (username,)
#             self.cursor.execute(search_sql,search_values)
#             search_results = self.cursor.fetchall()
#             if len(search_results) == 0:
#                 messagebox.showerror("修改失败","修改失败,该用户未注册!")
#             else:
#                 old_password = search_results[0][2]
#                 if password == check_password:
#                     if check_password == old_password:
#                         messagebox.showerror("修改失败","修改失败,新密码与原密码相同!")
#                     else:
#                         change_sql = "update user set password = %s where username = %s"
#                         change_values = (check_password,username)
#                         self.cursor.execute(change_sql,change_values)
#                         self.db.commit()
#                         if self.cursor.rowcount == 0:
#                             messagebox.showerror("修改失败","修改失败,请稍候再试!")
#                         else:
#                             messagebox.showinfo("修改成功","恭喜你,修改成功!")
#
#                             self.change_root.destroy()
#
#                             # 创建登陆GUI
#                             self.login_root = tk.Tk()
#                             self.login_root.title("智慧养鸡场监测系统")
#                             self.login_root.geometry("400x200")
#
#                             # 初始化用户名和密码
#                             self.login_username = tk.StringVar()
#                             self.login_password = tk.StringVar()
#
#                             # 标题文字
#                             title_label = tk.Label(self.login_root, text="智慧养鸡场监测系统", font=("Arial", 16))
#                             title_label.place(x=100,y=30)
#
#                             # 用户名和密码输入框
#                             tk.Label(self.login_root, text="用户名:").place(x=100,y=80)
#                             self.login_username_entry = tk.Entry(self.login_root, textvariable=self.login_username)
#                             self.login_username_entry.place(x=150,y=80)
#
#                             tk.Label(self.login_root, text="密码:").place(x=100,y=120)
#                             self.login_password_entry = tk.Entry(self.login_root, textvariable=self.login_password, show="*")
#                             self.login_password_entry.place(x=150,y=120)
#
#                             # 修改密码标签
#                             self.change_label = tk.Label(self.login_root,text="忘记密码?",fg="blue")
#                             self.change_label.place(x=300,y=120)
#                             self.change_label.bind("<Button-1>",self.change)
#
#                             # 登陆和注册按钮
#                             self.login_button = tk.Button(self.login_root, text="登陆", command=self.login)
#                             self.login_button.place(x=130,y=150)
#
#                             self.register_button = tk.Button(self.login_root, text="注册", command=self.register)
#                             self.register_button.place(x=230,y=150)
#                 else:
#                     messagebox.showerror("修改失败","修改失败,两次密码不一样!")
#
#     def update(self):
#         # 将两个画板放在GUI中
#         self.can1.pack(side=tk.LEFT)
#         self.can2.pack(side=tk.RIGHT)
#
#         ret, frame = self.cap.read()
#         if ret:
#             # 将图片转为tkinter可用的格式
#             frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#             frame = cv2.resize(frame, (540, 480))
#             img = Image.fromarray(frame)
#             imgtk = ImageTk.PhotoImage(image=img)
#
#             # 加载视频流
#             self.can1.create_image(0, 0, image=imgtk, anchor=tk.NW)
#             self.can1.img = imgtk
#
#             #使用cuda加速检测模型的输入数据
#             frame_tensor = torch.from_numpy(frame).permute(2, 0, 1).float() / 255.0
#             #frame_tensor = frame_tensor.cuda()
#
#             # 检测模型1
#             detections1 = self.model1(frame_tensor.unsqueeze(0))
#             detections1 = non_max_suppression(detections1[0], conf_thres=0.1, iou_thres=0.3)
#
#             # 检测模型2
#             detections2 = self.model2(frame_tensor.unsqueeze(0))
#             detections2 = non_max_suppression(detections2[0], conf_thres=0.1, iou_thres=0.5)
#
#             # 当检测到数字时才进行后续步骤
#             if detections2 is not None and len(detections2) > 0:
#                 for det in detections2[0]:
#                     # 监测到的鸡和鸡蛋数量
#                     count_class_0 = 0
#                     count_class_1 = 0
#                     xyxy = det[:4]
#                     conf = det[4]
#                     # 由于打标签时从0开始，实际中数字1识别成0，故这里加1
#                     cls = int(det[5]) + 1
#
#                     interested_classes = [1, 2, 19, 3, 0, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69]
#                     if cls in interested_classes:
#                         label = f'number: {cls} ({conf:.2f})'
#
#                         # 计算鸡笼的坐标
#                         if len(str(cls)) == 2:
#                             self.num_actual_width = 25
#                         elif len(str(cls)) == 1:
#                             self.num_actual_width = 20
#
#                         rela = self.num_actual_width / (int(xyxy[2]) - int(xyxy[0]))
#
#                         pixel_x_offset = int(self.actual_x_offset / rela)
#                         pixel_y_offset = int(self.actual_y_offset / rela)
#
#                         pixel_width = int(self.actual_width / rela)
#                         pixel_height = int(self.actual_height / rela)
#
#                         cage_top_left = (int(xyxy[0]) - pixel_x_offset,int(xyxy[3]) + pixel_y_offset)
#                         cage_bottom_right = (int(xyxy[0]) - pixel_x_offset + pixel_width,int(xyxy[3]) + pixel_y_offset + pixel_height)
#
#                         cv2.rectangle(frame, (cage_top_left[0], cage_top_left[1]),(cage_bottom_right[0], cage_bottom_right[1]), (255, 0, 0), 2)
#
#                         # 处理监测到的鸡和鸡蛋
#                         if detections1 is not None and len(detections1) > 0:
#                             for det1 in detections1[0]:
#                                 xyxy1 = det1[:4]
#                                 conf1 = det1[4]
#                                 cls1 = int(det1[5])
#
#                                 # 计算鸡和鸡蛋的中心坐标
#                                 middle_x = xyxy1[0] + (xyxy1[2] - xyxy1[0]) / 2 - 5
#                                 middle_y = xyxy1[1] + (xyxy1[3] - xyxy1[1]) / 2 - 10
#                                 if cls1 == 0:
#                                     # 只监测在鸡笼内的鸡和鸡蛋
#                                     if cage_top_left[0] < middle_x < cage_bottom_right[0] and cage_top_left[1] < \
#                                                     middle_y < cage_bottom_right[1]:
#                                     # label1 = f'ck: {conf1:.2f}'
#                                     # cv2.rectangle(frame, (int(xyxy1[0]), int(xyxy1[1])),(int(xyxy1[2]), int(xyxy1[3])), (0, 255, 0), 2)
#                                     # cv2.putText(frame, label1, (int(xyxy1[0]), int(xyxy1[1]) - 10),
#                                     #             cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
#                                     # count_class_0 += 1
#                                         label1 = f'ck: {conf1:.2f}'
#                                         cv2.rectangle(frame, (int(xyxy1[0]), int(xyxy1[1])),
#                                                         (int(xyxy1[2]), int(xyxy1[3])), (0, 255, 0), 2)
#                                         cv2.putText(frame, label1, (int(xyxy1[0]), int(xyxy1[1]) - 10),
#                                                     cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
#                                         count_class_0 += 1
#
#                                 elif cls1 == 1:
#                                     if cage_top_left[0] < middle_x < cage_bottom_right[0] and cage_top_left[1] < \
#                                                     middle_y < cage_bottom_right[1]:
#                                     # label1 = f'egg: {conf1:.2f}'
#                                     # cv2.rectangle(frame, (int(xyxy1[0]), int(xyxy1[1])),
#                                     #                 (int(xyxy1[2]), int(xyxy1[3])), (0, 255, 0), 2)
#                                     # cv2.putText(frame, label1, (int(xyxy1[0]), int(xyxy1[1]) - 10),
#                                     #             cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
#                                     # count_class_1 += 1
#                                         label1 = f'egg: {conf1:.2f}'
#                                         cv2.rectangle(frame, (int(xyxy1[0]), int(xyxy1[1])),
#                                                         (int(xyxy1[2]), int(xyxy1[3])), (0, 255, 0), 2)
#                                         cv2.putText(frame, label1, (int(xyxy1[0]), int(xyxy1[1]) - 10),
#                                                     cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
#                                         count_class_1 += 1
#
#                         cv2.rectangle(frame, (int(xyxy[0]), int(xyxy[1])), (int(xyxy[2]), int(xyxy[3])),(0, 255, 0), 2)
#
#                         cv2.putText(frame, label, (int(xyxy[0]), int(xyxy[1]) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5,(0, 255, 0), 2)
#
#                         # 获得鸡笼号
#                         # def get_detected_cage_number(detections):
#                         #     if detections is not None and len(detections) > 0:
#                         #         for det in detections[0]:
#                         #             cls = int(det[5]) + 1
#                         #             print("2:",cls)
#                         #             return cls
#                         #     return None
#
#                         # detected_cage_number = get_detected_cage_number(detections2)
#                         # cls = detected_cage_number
#
#                         # 判断鸡笼号是否在范围内
#                         if cls in range(1, 71):
#                             current_row1 = 1
#                             current_row2 = 1
#                             current_column1 = cls
#                             current_column2 = cls
#                             if current_column1 > 50:
#                                 current_column1 = 50
#                             if current_column2 > 50:
#                                 current_column2 = 50
#
#                             # 修改鸡的表格的数量
#                             chicken_current_row_item = self.tree1.get_children()[current_row1 - 1]
#                             chicken_current_values = self.tree1.item(chicken_current_row_item, 'values')
#                             chicken_new_values = list(chicken_current_values)
#                             c_count = int(chicken_new_values[current_column1])
#                             if count_class_0 > c_count:
#                                 chicken_new_values[current_column1] = [count_class_0]
#                             self.tree1.item(chicken_current_row_item, values=chicken_new_values)
#
#                             # 修改鸡蛋的表格的数量
#                             egg_current_row_item = self.tree2.get_children()[current_row2 - 1]
#                             egg_current_values = self.tree2.item(egg_current_row_item, 'values')
#                             egg_new_values = list(egg_current_values)
#                             e_count = int(egg_new_values[current_column2])
#                             if count_class_1 > e_count:
#                                 egg_new_values[current_column2] = [count_class_1]
#                             self.tree2.item(egg_current_row_item, values=egg_new_values)
#
#                             search_sql = "select * from cage_one where id = %s"
#                             search_values = (current_column1,)
#                             self.cursor.execute(search_sql,search_values)
#                             search_results = self.cursor.fetchall()
#
#                             # 将鸡和鸡蛋的数量存入数据库
#                             if type(chicken_new_values[current_column1]) == str:
#                                 chicken_count = int(chicken_new_values[current_column1])
#                             elif type(chicken_new_values[current_column1]) == list:
#                                 chicken_count = int(chicken_new_values[current_column1][0])
#
#                             if type(egg_new_values[current_column1]) == str:
#                                 egg_count = int(egg_new_values[current_column1])
#                             elif type(egg_new_values[current_column1]) == list:
#                                 egg_count = int(egg_new_values[current_column1][0])
#
#                             if len(search_results) == 0:
#                                 insert_sql = "insert into cage_one (id,chicken_count,egg_count) values (%s,%s,%s)"
#                                 insert_values = (current_column1,chicken_count,egg_count)
#                                 self.cursor.execute(insert_sql,insert_values)
#                                 self.db.commit()
#
#                             else:
#                                 update_sql = "update cage_one set chicken_count = %s , egg_count = %s where id = %s"
#                                 update_values = (chicken_count,egg_count,current_column1)
#                                 self.cursor.execute(update_sql,update_values)
#                                 self.db.commit()
#
#                     frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#                     img = Image.fromarray(frame)
#                     imgtk = ImageTk.PhotoImage(image=img)
#
#                     self.can2.create_image(0, 0, image=imgtk, anchor=tk.NW)
#                     self.can2.img = imgtk
#
#         self.root.after(25,self.update)
#         self.root.update()
#
#     # 函数来处理开始按钮点击事件
#     def start_monitor(self):
#         self.start_button.config(state=tk.DISABLED)
#         self.stop_button.config(state=tk.NORMAL)
#
#         self.image_label.destroy()
#
#         self.can1 = tk.Canvas(self.frame,height=480,width=540)
#         self.can2 = tk.Canvas(self.frame,height=480,width=540)
#
#         self.cap = cv2.VideoCapture(self.video_path)
#
#         self.update()
#
#     # 函数来处理停止按钮点击事件
#     def stop_monitor(self):
#         self.start_button.config(state=tk.NORMAL)
#         self.stop_button.config(state=tk.DISABLED)
#
#         self.cap.release()
#
#         self.can1.destroy()
#         self.can2.destroy()
#
#         self.image_label = tk.Label(self.frame,width=1200,height=600)
#         self.image_label.pack(side="left")
#         self.image_label.config(image=self.image)
#         self.image_label.photo = self.image
#
#         # 释放显存，防止爆显存
#         #torch.cuda.empty_cache()
#
#         self.root.update()
#
# if __name__ == '__main__':
#     detect = Detect_Chicken()
#     detect.login_root.mainloop()
# # 环境就是cv
# !/usr/bin/env python3
# -*- coding:utf-8 -*-

import cv2
import torch
import tkinter as tk
import mysql.connector
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
from yolov5.models.experimental import attempt_load
from yolov5.utils.general import non_max_suppression
from datetime import datetime
import csv
# import os


class Detect_Chicken():
    def __init__(self):
        # 创建登陆GUI
        self.login_root = tk.Tk()
        self.login_root.title("智慧养鸡场检测系统")
        self.login_root.geometry("400x200")

        # 初始化用户名和密码
        self.login_username = tk.StringVar()
        self.login_password = tk.StringVar()

        # 标题文字
        title_label = tk.Label(self.login_root, text="智慧养鸡场检测系统", font=("Arial", 16))
        title_label.place(x=100, y=30)

        # 用户名和密码输入框
        tk.Label(self.login_root, text="用户名:").place(x=100, y=80)
        self.login_username_entry = tk.Entry(self.login_root, textvariable=self.login_username)
        self.login_username_entry.place(x=150, y=80)

        tk.Label(self.login_root, text="密码:").place(x=100, y=120)
        self.login_password_entry = tk.Entry(self.login_root, textvariable=self.login_password, show="*")
        self.login_password_entry.place(x=150, y=120)

        # 修改密码标签
        self.change_label = tk.Label(self.login_root, text="忘记密码?", fg="blue")
        self.change_label.place(x=300, y=120)
        self.change_label.bind("<Button-1>", self.change)

        # 登陆和注册按钮
        self.login_button = tk.Button(self.login_root, text="登陆", command=self.login)
        self.login_button.place(x=130, y=150)

        self.register_button = tk.Button(self.login_root, text="注册", command=self.register)
        self.register_button.place(x=230, y=150)

        # 连接数据库
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="123456",
            database="smart_chicken"
        )
        self.cursor = self.db.cursor()

    def login(self):
        # 登陆验证逻辑（这里只是示例)
        username_input = self.login_username.get()
        password_input = self.login_password.get()
        if username_input == "" or password_input == "":
            messagebox.showerror("登陆失败", "登陆失败,用户名或密码不能为空!")
        else:
            sql = "select * from user where username = %s and password = %s"
            values = (username_input, password_input)
            self.cursor.execute(sql, values)
            results = self.cursor.fetchall()
            if len(results) != 0:
                messagebox.showinfo("登陆成功", "欢迎进入智慧养鸡场检测系统！")

                # 销毁登陆GUI
                self.login_root.destroy()

                # 创建监测GUI
                self.root = tk.Tk()
                self.root.title("智慧养鸡场检测系统")
                self.root.geometry("1421x800")

                # 创建框架，存储图片
                self.frame = ttk.Frame(self.root)
                self.frame.pack()

                # GUI封面图片地址
                self.image_path = "C:\yolov5-ceshi\yolov5-ceshi\yolov5-ceshijitou\images\img.png"

                # 监测视频地址
                self.video_path = "C:\\Users\小房\Desktop\\1.mp4"
                # self.video_path = "C:\\Users\小房\Desktop\\3.mp4"

                # self.video_stream_url = 'rtsp://admin:qwer123456@192.168.43.228:554/stream1'
                # self.cap = cv2.VideoCapture(self.video_stream_url)

                # 创建表格，存放鸡的数量
                self.tree1 = ttk.Treeview(self.root, columns=[""] + [f"{i + 1}" for i in range(50)], show="headings")
                self.data1 = [["A"] + ["0"] * 50, ["B"] + ["0"] * 50, ["C"] + ["0"] * 50, ["D"] + ["0"] * 50]
                for i in range(50):
                    self.tree1.heading(f"{i + 1}", text=f"{i + 1}")
                for j in range(50):
                    self.tree1.column(f"{j + 1}", width=24)
                for row in self.data1:
                    self.tree1.insert("", "end", values=row)
                self.tree1.heading("0", text="鸡的数量")
                self.tree1.pack()
                self.tree1.place(x=10, y=500)

                # 创建表格，存放鸡蛋的数量
                self.tree2 = ttk.Treeview(self.root, columns=[""] + [f"{i + 1}" for i in range(50)], show="headings")
                self.data2 = [["A"] + ["0"] * 50, ["B"] + ["0"] * 50, ["C"] + ["0"] * 50, ["D"] + ["0"] * 50]
                for i in range(50):
                    self.tree2.heading(f"{i + 1}", text=f"{i + 1}")
                for j in range(50):
                    self.tree2.column(f"{j + 1}", width=24)
                for row in self.data2:
                    self.tree2.insert("", "end", values=row)
                self.tree2.heading("0", text="鸡蛋的数量")
                self.tree2.pack()
                self.tree2.place(x=10, y=630)

                # 创建画板，存放视频流
                self.can1 = tk.Canvas(self.frame, height=480, width=540)

                # 创建画板，存放监测结果流
                self.can2 = tk.Canvas(self.frame, height=480, width=540)

                # 将封面的图片转换为tkinter可用的格式
                self.image = cv2.imread(self.image_path)
                self.image = cv2.resize(self.image, (1200, 600))
                self.image = Image.fromarray(self.image)
                self.image = ImageTk.PhotoImage(image=self.image)

                # 创建标签，存放封面图片
                self.image_label = tk.Label(self.frame, width=1200, height=600)
                self.image_label.pack(side="left")
                self.image_label.config(image=self.image)
                self.image_label.photo = self.image

                # 创建开始监测按钮
                self.start_button = tk.Button(self.root, text="开始监控", command=self.start_monitor)
                self.start_button.place(x=0, y=10)

                # 创建停止监测按钮
                self.stop_button = tk.Button(self.root, text="停止监控", state=tk.DISABLED, command=self.stop_monitor)
                self.stop_button.place(x=0, y=70)

                # 创建产蛋记录按钮
                self.record_button = tk.Button(self.root, text="产蛋记录", state=tk.NORMAL, command=self.record_egg)
                self.record_button.place(x=0, y=140)


                # 创建一个标签显示产蛋记录信息
                self.record_label = tk.Label(self.root, text="当前产蛋记录：无", font=("Arial", 12))
                self.record_label.place(x=10, y=170)



                # 打开摄像头
                self.cap = cv2.VideoCapture(self.video_path)
                # self.cap = cv2.VideoCapture(self.video_stream_url)

                # 加载目标检测模型
                self.model1 = attempt_load(
                    "C:\yolov5-ceshi\yolov5-ceshi\yolov5-ceshijitou\\runs\\train\exp7\weights\\best.pt")
                self.model2 = attempt_load(
                    "C:\yolov5-ceshi\yolov5-ceshi\yolov5-ceshijitou\\runs\\train\\exp26\weights\\best.pt")

                # 使用cuda加速模型检测
                # self.model1 = self.model1.cuda()
                # self.model2 = self.model2.cuda()

                # 鸡笼的实际宽度和高度
                self.actual_width = 180
                self.actual_height = 150

                # 数字的实际宽度
                self.num_actual_width = 20

                # 数字与鸡笼在x和y轴上的实际偏移误差
                self.actual_x_offset = 80
                self.actual_y_offset = 10
            else:
                messagebox.showerror("登陆失败", "登陆失败,用户名或密码错误!")

    def register(self):
        self.login_root.destroy()

        # 创建注册GUI
        self.register_root = tk.Tk()
        self.register_root.title("智慧养鸡场检测系统")
        self.register_root.geometry("400x200")

        # 初始化用户名和密码
        self.register_username = tk.StringVar()
        self.register_password = tk.StringVar()

        # 标题文字
        title_label = tk.Label(self.register_root, text="新用户注册", font=("Arial", 16))
        title_label.place(x=160, y=30)

        # 用户名和密码输入框
        tk.Label(self.register_root, text="用户名:").place(x=100, y=80)
        self.register_username_entry = tk.Entry(self.register_root, textvariable=self.register_username)
        self.register_username_entry.place(x=150, y=80)

        tk.Label(self.register_root, text="密码:").place(x=100, y=120)
        self.register_password_entry = tk.Entry(self.register_root, textvariable=self.register_password, show="*")
        self.register_password_entry.place(x=150, y=120)

        # 注册按钮
        self.register_user_button = tk.Button(self.register_root, text="确认注册", command=self.register_user)
        self.register_user_button.place(x=180, y=150)

    def register_user(self):
        username = self.register_username.get()
        password = self.register_password.get()
        if username == "" or password == "":
            messagebox.showerror("注册失败", "注册失败,用户名或密码不能为空!")
        else:
            search_sql = "select * from user where username = %s"
            search_values = (username,)
            self.cursor.execute(search_sql, search_values)
            search_results = self.cursor.fetchall()
            if len(search_results) != 0:
                messagebox.showerror("注册失败", "注册失败,用户名已存在!")
            else:
                insert_sql = "insert into user (username,password) values (%s,%s)"
                insert_values = (username, password)
                self.cursor.execute(insert_sql, insert_values)
                self.db.commit()
                insert_results = self.cursor.rowcount
                if insert_results == 0:
                    messagebox.showerror("注册失败", "注册失败,请稍后再试!")
                else:
                    messagebox.showinfo("注册成功", "恭喜您,注册成功!")

                self.register_root.destroy()

                # 创建登陆GUI
                self.login_root = tk.Tk()
                self.login_root.title("智慧养鸡场检测系统")
                self.login_root.geometry("400x200")

                # 初始化用户名和密码
                self.login_username = tk.StringVar()
                self.login_password = tk.StringVar()

                # 标题文字
                title_label = tk.Label(self.login_root, text="智慧养鸡场检测系统", font=("Arial", 16))
                title_label.place(x=100, y=30)

                # 用户名和密码输入框
                tk.Label(self.login_root, text="用户名:").place(x=100, y=80)
                self.login_username_entry = tk.Entry(self.login_root, textvariable=self.login_username)
                self.login_username_entry.place(x=150, y=80)

                tk.Label(self.login_root, text="密码:").place(x=100, y=120)
                self.login_password_entry = tk.Entry(self.login_root, textvariable=self.login_password, show="*")
                self.login_password_entry.place(x=150, y=120)

                # 修改密码标签
                self.change_label = tk.Label(self.login_root, text="忘记密码?", fg="blue")
                self.change_label.place(x=300, y=120)
                self.change_label.bind("<Button-1>", self.change)

                # 登陆和注册按钮
                self.login_button = tk.Button(self.login_root, text="登陆", command=self.login)
                self.login_button.place(x=130, y=150)

                self.register_button = tk.Button(self.login_root, text="注册", command=self.register)
                self.register_button.place(x=230, y=150)

    def change(self, event):
        self.login_root.destroy()

        # 创建注册GUI
        self.change_root = tk.Tk()
        self.change_root.title("智慧养鸡场检测系统")
        self.change_root.geometry("400x200")

        # 初始化用户名和密码
        self.change_username = tk.StringVar()
        self.change_password = tk.StringVar()
        self.check_change_password = tk.StringVar()

        # 标题文字
        title_label = tk.Label(self.change_root, text="修改密码", font=("Arial", 16))
        title_label.place(x=160, y=15)

        # 用户名和密码输入框
        tk.Label(self.change_root, text="用户名:").place(x=100, y=40)
        self.change_username_entry = tk.Entry(self.change_root, textvariable=self.change_username)
        self.change_username_entry.place(x=150, y=40)

        tk.Label(self.change_root, text="新密码:").place(x=100, y=80)
        self.change_password_entry = tk.Entry(self.change_root, textvariable=self.change_password, show="*")
        self.change_password_entry.place(x=150, y=80)

        tk.Label(self.change_root, text="确认新密码:").place(x=100, y=120)
        self.check_change_password_entry = tk.Entry(self.change_root, textvariable=self.check_change_password, show="*")
        self.check_change_password_entry.place(x=180, y=120)

        # 登陆和注册按钮
        self.change_user_button = tk.Button(self.change_root, text="修改密码", command=self.change_user)
        self.change_user_button.place(x=150, y=150)

    def change_user(self):
        username = self.change_username.get()
        password = self.change_password.get()
        check_password = self.check_change_password.get()
        if username == "" or password == "" or check_password == "":
            messagebox.showerror("修改失败", "修改失败,所填信息不能为空!")
        else:
            search_sql = "select * from user where username = %s"
            search_values = (username,)
            self.cursor.execute(search_sql, search_values)
            search_results = self.cursor.fetchall()
            if len(search_results) == 0:
                messagebox.showerror("修改失败", "修改失败,该用户未注册!")
            else:
                old_password = search_results[0][2]
                if password == check_password:
                    if check_password == old_password:
                        messagebox.showerror("修改失败", "修改失败,新密码与原密码相同!")
                    else:
                        change_sql = "update user set password = %s where username = %s"
                        change_values = (check_password, username)
                        self.cursor.execute(change_sql, change_values)
                        self.db.commit()
                        if self.cursor.rowcount == 0:
                            messagebox.showerror("修改失败", "修改失败,请稍候再试!")
                        else:
                            messagebox.showinfo("修改成功", "恭喜你,修改成功!")

                            self.change_root.destroy()

                            # 创建登陆GUI
                            self.login_root = tk.Tk()
                            self.login_root.title("智慧养鸡场检测系统")
                            self.login_root.geometry("400x200")

                            # 初始化用户名和密码
                            self.login_username = tk.StringVar()
                            self.login_password = tk.StringVar()

                            # 标题文字
                            title_label = tk.Label(self.login_root, text="智慧养鸡场检测系统", font=("Arial", 16))
                            title_label.place(x=100, y=30)

                            # 用户名和密码输入框
                            tk.Label(self.login_root, text="用户名:").place(x=100, y=80)
                            self.login_username_entry = tk.Entry(self.login_root, textvariable=self.login_username)
                            self.login_username_entry.place(x=150, y=80)

                            tk.Label(self.login_root, text="密码:").place(x=100, y=120)
                            self.login_password_entry = tk.Entry(self.login_root, textvariable=self.login_password,
                                                                 show="*")
                            self.login_password_entry.place(x=150, y=120)

                            # 修改密码标签
                            self.change_label = tk.Label(self.login_root, text="忘记密码?", fg="blue")
                            self.change_label.place(x=300, y=120)
                            self.change_label.bind("<Button-1>", self.change)

                            # 登陆和注册按钮
                            self.login_button = tk.Button(self.login_root, text="登陆", command=self.login)
                            self.login_button.place(x=130, y=150)

                            self.register_button = tk.Button(self.login_root, text="注册", command=self.register)
                            self.register_button.place(x=230, y=150)
                else:
                    messagebox.showerror("修改失败", "修改失败,两次密码不一样!")

    def update(self):
        # 将两个画板放在GUI中
        self.can1.pack(side=tk.LEFT)
        self.can2.pack(side=tk.RIGHT)

        ret, frame = self.cap.read()
        if ret:
            # 将图片转为tkinter可用的格式
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            frame = cv2.resize(frame, (540, 480))
            img = Image.fromarray(frame)
            imgtk = ImageTk.PhotoImage(image=img)

            # 加载视频流
            self.can1.create_image(0, 0, image=imgtk, anchor=tk.NW)
            self.can1.img = imgtk

            # 使用cuda加速检测模型的输入数据
            frame_tensor = torch.from_numpy(frame).permute(2, 0, 1).float() / 255.0
            # frame_tensor = frame_tensor.cuda()

            # 检测模型1
            detections1 = self.model1(frame_tensor.unsqueeze(0))
            detections1 = non_max_suppression(detections1[0], conf_thres=0.1, iou_thres=0.3)

            # 检测模型2
            detections2 = self.model2(frame_tensor.unsqueeze(0))
            detections2 = non_max_suppression(detections2[0], conf_thres=0.1, iou_thres=0.5)

            # 当检测到数字时才进行后续步骤
            if detections2 is not None and len(detections2) > 0:
                for det in detections2[0]:
                    # 监测到的鸡和鸡蛋数量
                    count_class_0 = 0
                    count_class_1 = 0
                    xyxy = det[:4]
                    conf = det[4]
                    # 由于打标签时从0开始，实际中数字1识别成0，故这里加1
                    cls = int(det[5]) + 1

                    interested_classes = [1, 2, 19, 3, 0, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21,
                                          22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40,
                                          41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59,
                                          60, 61, 62, 63, 64, 65, 66, 67, 68, 69]
                    if cls in interested_classes:
                        label = f'number: {cls} ({conf:.2f})'

                        # 计算鸡笼的坐标
                        if len(str(cls)) == 2:
                            self.num_actual_width = 25
                        elif len(str(cls)) == 1:
                            self.num_actual_width = 20

                        rela = self.num_actual_width / (int(xyxy[2]) - int(xyxy[0]))

                        pixel_x_offset = int(self.actual_x_offset / rela)
                        pixel_y_offset = int(self.actual_y_offset / rela)

                        pixel_width = int(self.actual_width / rela)
                        pixel_height = int(self.actual_height / rela)

                        cage_top_left = (int(xyxy[0]) - pixel_x_offset, int(xyxy[3]) + pixel_y_offset)
                        cage_bottom_right = (
                        int(xyxy[0]) - pixel_x_offset + pixel_width, int(xyxy[3]) + pixel_y_offset + pixel_height)

                        cv2.rectangle(frame, (cage_top_left[0], cage_top_left[1]),
                                      (cage_bottom_right[0], cage_bottom_right[1]), (255, 0, 0), 2)

                        # 处理监测到的鸡和鸡蛋
                        if detections1 is not None and len(detections1) > 0:
                            for det1 in detections1[0]:
                                xyxy1 = det1[:4]
                                conf1 = det1[4]
                                cls1 = int(det1[5])

                                # 计算鸡和鸡蛋的中心坐标
                                middle_x = xyxy1[0] + (xyxy1[2] - xyxy1[0]) / 2 - 5
                                middle_y = xyxy1[1] + (xyxy1[3] - xyxy1[1]) / 2 - 10
                                if cls1 == 0:
                                    # 只监测在鸡笼内的鸡和鸡蛋
                                    if cage_top_left[0] < middle_x < cage_bottom_right[0] and cage_top_left[1] < \
                                            middle_y < cage_bottom_right[1]:
                                        # label1 = f'ck: {conf1:.2f}'
                                        # cv2.rectangle(frame, (int(xyxy1[0]), int(xyxy1[1])),(int(xyxy1[2]), int(xyxy1[3])), (0, 255, 0), 2)
                                        # cv2.putText(frame, label1, (int(xyxy1[0]), int(xyxy1[1]) - 10),
                                        #             cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                                        # count_class_0 += 1
                                        label1 = f'ck: {conf1:.2f}'
                                        cv2.rectangle(frame, (int(xyxy1[0]), int(xyxy1[1])),
                                                      (int(xyxy1[2]), int(xyxy1[3])), (0, 255, 0), 2)
                                        cv2.putText(frame, label1, (int(xyxy1[0]), int(xyxy1[1]) - 10),
                                                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                                        count_class_0 += 1

                                elif cls1 == 1:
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

                        cv2.rectangle(frame, (int(xyxy[0]), int(xyxy[1])), (int(xyxy[2]), int(xyxy[3])), (0, 255, 0), 2)

                        cv2.putText(frame, label, (int(xyxy[0]), int(xyxy[1]) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                                    (0, 255, 0), 2)

                        # 获得鸡笼号
                        # def get_detected_cage_number(detections):
                        #     if detections is not None and len(detections) > 0:
                        #         for det in detections[0]:
                        #             cls = int(det[5]) + 1
                        #             print("2:",cls)
                        #             return cls
                        #     return None

                        # detected_cage_number = get_detected_cage_number(detections2)
                        # cls = detected_cage_number

                        # 判断鸡笼号是否在范围内
                        if cls in range(1, 71):
                            current_row1 = 1
                            current_row2 = 1
                            current_column1 = cls
                            current_column2 = cls
                            if current_column1 > 50:
                                current_column1 = 50
                            if current_column2 > 50:
                                current_column2 = 50

                            # 修改鸡的表格的数量
                            chicken_current_row_item = self.tree1.get_children()[current_row1 - 1]
                            chicken_current_values = self.tree1.item(chicken_current_row_item, 'values')
                            chicken_new_values = list(chicken_current_values)
                            c_count = int(chicken_new_values[current_column1])
                            if count_class_0 > c_count:
                                chicken_new_values[current_column1] = [count_class_0]
                            self.tree1.item(chicken_current_row_item, values=chicken_new_values)

                            # 修改鸡蛋的表格的数量
                            egg_current_row_item = self.tree2.get_children()[current_row2 - 1]
                            egg_current_values = self.tree2.item(egg_current_row_item, 'values')
                            egg_new_values = list(egg_current_values)
                            e_count = int(egg_new_values[current_column2])
                            if count_class_1 > e_count:
                                egg_new_values[current_column2] = [count_class_1]
                            self.tree2.item(egg_current_row_item, values=egg_new_values)

                            search_sql = "select * from cage_one where id = %s"
                            search_values = (current_column1,)
                            self.cursor.execute(search_sql, search_values)
                            search_results = self.cursor.fetchall()

                            # 将鸡和鸡蛋的数量存入数据库
                            if type(chicken_new_values[current_column1]) == str:
                                chicken_count = int(chicken_new_values[current_column1])
                            elif type(chicken_new_values[current_column1]) == list:
                                chicken_count = int(chicken_new_values[current_column1][0])

                            if type(egg_new_values[current_column1]) == str:
                                egg_count = int(egg_new_values[current_column1])
                            elif type(egg_new_values[current_column1]) == list:
                                egg_count = int(egg_new_values[current_column1][0])

                            if len(search_results) == 0:
                                insert_sql = "insert into cage_one (id,chicken_count,egg_count) values (%s,%s,%s)"
                                insert_values = (current_column1, chicken_count, egg_count)
                                self.cursor.execute(insert_sql, insert_values)
                                self.db.commit()

                            else:
                                update_sql = "update cage_one set chicken_count = %s , egg_count = %s where id = %s"
                                update_values = (chicken_count, egg_count, current_column1)
                                self.cursor.execute(update_sql, update_values)
                                self.db.commit()

                    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    img = Image.fromarray(frame)
                    imgtk = ImageTk.PhotoImage(image=img)

                    self.can2.create_image(0, 0, image=imgtk, anchor=tk.NW)
                    self.can2.img = imgtk

        self.root.after(25, self.update)
        self.root.update()

    # 函数来处理开始按钮点击事件
    def start_monitor(self):
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)

        self.image_label.destroy()

        self.can1 = tk.Canvas(self.frame, height=480, width=540)
        self.can2 = tk.Canvas(self.frame, height=480, width=540)

        self.cap = cv2.VideoCapture(self.video_path)
        # self.cap = cv2.VideoCapture(self.video_stream_url)

        self.update()

    # 函数来处理停止按钮点击事件
    def stop_monitor(self):
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)

        self.cap.release()

        self.can1.destroy()
        self.can2.destroy()

        self.image_label = tk.Label(self.frame, width=1200, height=600)
        self.image_label.pack(side="left")
        self.image_label.config(image=self.image)
        self.image_label.photo = self.image

        # 释放显存，防止爆显存
        # torch.cuda.empty_cache()

        self.root.update()


    def record_egg(self):
        # 创建一个弹窗供用户输入产蛋记录
        record_window = tk.Toplevel(self.root)
        record_window.title("产蛋记录")

        # 日期输入提示（指定格式 YYYY-MM-DD）
        tk.Label(record_window, text="日期 (YYYY-MM-DD):").grid(row=0, column=0, pady=5)
        entry_date = tk.Entry(record_window)
        entry_date.grid(row=0, column=1, pady=5)

        # 产蛋数量输入提示
        tk.Label(record_window, text="产蛋数量:").grid(row=1, column=0, pady=5)
        entry_quantity = tk.Entry(record_window)
        entry_quantity.grid(row=1, column=1, pady=5)

        # 提交按钮：调用 submit_record 函数进行记录
        tk.Button(record_window, text="提交",
                  command=lambda: self.submit_record(entry_date.get(), entry_quantity.get(), record_window)).grid(row=2,
                                                                                                                  column=0,
                                                                                                                  columnspan=2,
                                                                                                                  pady=10)

    def submit_record(self, date, quantity, window):
        # 检查日期格式是否为 YYYY-MM-DD
        try:
            # 尝试将用户输入的日期转换为 datetime 对象，如果失败则格式不正确
            datetime.strptime(date, "%Y-%m-%d")
            if quantity.isdigit():

                # 将记录添加到历史记录列表
                record_message = f"日期: {date}, 产蛋数量: {quantity}"

                # 更新当前产蛋记录的显示
                self.record_label.config(text=f"当前产蛋记录：\n{record_message}")

                # 关闭记录窗口
                window.destroy()
                messagebox.showinfo("记录成功", "产蛋记录成功！")
            else:
                raise ValueError("产蛋数量无效，请输入数字。")
        except ValueError:
            messagebox.showerror("记录失败", "请输入有效的日期（格式：YYYY-MM-DD）和产蛋数量。")





if __name__ == '__main__':
    detect = Detect_Chicken()
    detect.login_root.mainloop()
# 环境就是cv