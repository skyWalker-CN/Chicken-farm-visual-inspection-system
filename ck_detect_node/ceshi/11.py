# # import cv2
# # import os
# #
# # def extract_frames(video_path, output_folder, frame_rate=1):
# #     # 确保输出文件夹存在，如果不存在则创建
# #     if not os.path.exists(output_folder):
# #         os.makedirs(output_folder)
# #
# #     # 使用OpenCV打开视频文件
# #     cap = cv2.VideoCapture(video_path)
# #     total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
# #     fps = cap.get(cv2.CAP_PROP_FPS)
# #     print("Total frames:", total_frames)
# #     print("FPS:", fps)
# #
# #     frame_count = 0
# #     while True:
# #         # 读取视频的帧
# #         ret, frame = cap.read()
# #         if not ret:
# #             break
# #
# #         # 计算当前帧对应的时间
# #         current_time = frame_count / fps
# #
# #         # 如果当前时间大于等于下一帧应该出现的时间，则保存该帧
# #         if current_time >= frame_rate:
# #             # frame_name = f"frame_{frame_count:05d}.jpg"
# #             frame_name = f"frame_time_{current_time:.2f}.jpg"
# #             frame_path = os.path.join(output_folder, frame_name)
# #             cv2.imwrite(frame_path, frame)
# #             print(f"Saved {frame_name}")
# #             # 更新下一帧应该出现的时间
# #             frame_rate += 1
# #
# #         frame_count += 1
# #
# #     cap.release()
# #
# # # 视频文件路径
# # video_path = "C:\\Users\小房\Desktop\\vvv.mp4"
# # # 输出文件夹路径
# # output_folder = "C:\yolov5-ceshi\yolov5-ceshi\yolov5-ceshijitou\ceshi\jpg"
# # # 保存帧的间隔，这里表示每秒抽取一帧
# # frame_rate = 0.05
# #
# # # 调用函数抽取帧
# # extract_frames(video_path, output_folder, frame_rate)
# #
# #
import cv2
import os
import time

def extract_frames(video_path, output_folder, interval_time=1):
    # 确保输出文件夹存在，如果不存在则创建
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # 使用OpenCV打开视频文件
    cap = cv2.VideoCapture(video_path)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    print("Total frames:", total_frames)
    print("FPS:", fps)

    frame_count = 0
    time_passed = 0
    while True:
        # 读取视频的帧
        ret, frame = cap.read()
        if not ret:
            break

        # 计算当前帧对应的时间
        current_time = frame_count / fps

        # 如果当前时间大于等于下一帧应该保存的时间，则保存该帧
        if current_time >= time_passed:
            # frame_name = f"frame_{frame_count:05d}.jpg"
            # frame_name = f"frame_time_{current_time:.2f}.jpg"
            # 获取当前系统时间作为图片的唯一文件名
            timestamp = time.strftime("%Y%m%d_%H%M%S")  # 时间格式：年-月-日_时-分-秒
            frame_name = f"frame_{timestamp}_{frame_count:05d}.jpg"
            frame_path = os.path.join(output_folder, frame_name)
            cv2.imwrite(frame_path, frame)
            print(f"Saved {frame_name}")
            # 更新下一帧应该保存的时间
            time_passed += interval_time

        frame_count += 1

    cap.release()

# 视频文件路径
video_path = r"C:\Users\小房\Desktop\离岗数据集\离岗数据集\新兴煤业-地面调度室-01_20250515151629\\111.mp4"
# 输出文件夹路径
output_folder = "C:\\yolov5-ceshi\\yolov5-ceshi\\yolov5-ceshijitou\\ceshi\\jpg"
# 保存帧的间隔，这里表示每0.05秒抽取一帧（每秒20帧）
interval_time = 0.2

# 调用函数抽取帧
extract_frames(video_path, output_folder, interval_time)

