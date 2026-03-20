import pandas as pd
import matplotlib.pyplot as plt

def plot_brand_pie_chart(file_path):
    # 读取 Excel 文件
    df = pd.read_excel(file_path)

    # 统计品牌出现的频率，并选择前10个品牌import pandas as pd
    # import matplotlib.pyplot as plt
    #
    # def plot_brand_pie_chart(file_path):
    #     # 读取 Excel 文件
    #     df = pd.read_excel(file_path)
    #
    #     # 统计品牌出现的频率，并选择前10个品牌
    #     brand_counts = df['品牌'].value_counts().nlargest(10)  # 取前10项
    #
    #     # 绘制饼状图
    #     plt.figure(figsize=(10, 6))
    #     plt.pie(brand_counts, labels=brand_counts.index, autopct='%1.1f%%', startangle=140, colors=plt.cm.Paired.colors)
    #     plt.title('品牌出现频率前10饼状图')
    #     plt.axis('equal')  # 使饼图保持圆形
    #     plt.rcParams["font.sans-serif"] = ["SimHei"]  # 显示中文
    #     plt.rcParams["axes.unicode_minus"] = False  # 解决负号显示问题
    #
    #     # 显示图表
    #     plt.show()
    #
    # # 调用函数，假设 Excel 文件名为 2024.xlsx
    # plot_brand_pie_chart('2024.xlsx')
    brand_counts = df['品牌'].value_counts().nlargest(5)  # 取前10项

    # 绘制饼状图
    plt.figure(figsize=(10, 6))
    plt.pie(brand_counts, labels=brand_counts.index, autopct='%1.1f%%', startangle=140, colors=plt.cm.Paired.colors)
    plt.title('品牌出现频率前10饼状图')
    plt.axis('equal')  # 使饼图保持圆形
    plt.rcParams["font.sans-serif"] = ["SimHei"]  # 显示中文
    plt.rcParams["axes.unicode_minus"] = False  # 解决负号显示问题

    # 显示图表
    plt.show()

# 调用函数，假设 Excel 文件名为 2024.xlsx
plot_brand_pie_chart('2024.xlsx')
