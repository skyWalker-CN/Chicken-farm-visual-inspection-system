import pandas as pd
import matplotlib.pyplot as plt


def plot_loss_comparison(file1, file2):
    # 读取数据
    # 读取数据
    data1 = pd.read_csv(file1)
    data2 = pd.read_csv(file2)

    # 打印实际列名
    print("File 1 columns:", data1.columns)
    print("File 2 columns:", data2.columns)

    # 自动匹配包含 'epoch' 和 'loss' 关键字的列
    epoch_col = [col for col in data1.columns if 'epoch' in col.lower()]
    loss_col = [col for col in data1.columns if 'loss' in col.lower()]

    # 确保找到正确的列
    if epoch_col and loss_col:
        epoch_col = epoch_col[0]  # 取第一个匹配的列
        loss_col = loss_col[5]

        # 绘图
        plt.figure(figsize=(8, 5))
        plt.plot(data1[epoch_col], data1[loss_col], label='Original', linestyle='--', marker='o')
        plt.plot(data2[epoch_col], data2[loss_col], label='Improved', linestyle='-', marker='s')

        plt.xlabel(epoch_col)
        plt.ylabel(loss_col)
        plt.title(f'{loss_col}')
        plt.legend()
        plt.grid()
        plt.show()
    else:
        print("Error: Could not find suitable 'epoch' and 'loss' columns in CSV files.")
#     data1 = pd.read_csv(file1)
#     data2 = pd.read_csv(file2)
#
#     # 假设数据包含 'epoch' 和 'loss' 两列
#     if {'epoch', 'train/box_loss'}.issubset(data1.columns) and {'epoch', 'train/box_loss'}.issubset(data2.columns):
#         plt.figure(figsize=(8, 5))
#         plt.plot(data1['epoch'], data1['train/box_loss'], label='Original Model', linestyle='--', marker='o')
#         plt.plot(data2['epoch'], data2['train/box_loss'], label='Improved Model', linestyle='-', marker='s')
#
#         plt.xlabel('Epoch')
#         plt.ylabel('train/box_loss')
#         plt.title('train/box_loss Comparison Between Original and Improved Models')
#         plt.legend()
#         plt.grid()
#         plt.show()
#     else:
#         print("Error: CSV files must contain 'epoch' and 'loss' columns.")
#
#
# 你可以替换成你的数据文件路径
file1 = 'C:\\Users\小房\Desktop\\results.csv'  # 原模型数据文件
file2 = 'C:\\Users\小房\Desktop\\results1.csv'  # 改进模型数据文件
plot_loss_comparison(file1, file2)
