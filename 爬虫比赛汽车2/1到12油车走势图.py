import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# 数据
months = list(range(1, 13))  # 1到12月
values = [
    470749, 266949, 457764, 432998, 504335, 508350, 506497, 595425, 662666, 703306, 759542, 739797
]

# 绘制折线图
plt.plot(months, values, marker='o', linestyle='-', color='b')
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 添加标题和标签
plt.title('电车销量图', fontsize=14)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Value (百万)', fontsize=12)

# 设置x轴的标签为月份，确保标签数量与months一致
plt.xticks(months, ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月'])
plt.ylim(bottom=200000, top=1100000)
# # 设置纵坐标为10^6单位
# formatter = FuncFormatter(lambda x, _: f'{x * 1e-6:.1f}M')
# plt.gca().yaxis.set_major_formatter(formatter)

# 显示网格
plt.grid(True)

# 显示图形
plt.show()
