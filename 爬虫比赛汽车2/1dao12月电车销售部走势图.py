import matplotlib.pyplot as plt

# 数据
months = list(range(1, 13))  # 1到12月
values = [
    705132, 667374, 686646, 648330, 756502, 762525, 759745, 822137, 913998, 1004959, 1039313, 1009695
]

# 绘制折线图
plt.plot(months, values, marker='o', linestyle='-', color='green')
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 添加标题和标签
plt.title('油车销量图', fontsize=14)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Value (百万)', fontsize=12)

# 设置x轴的标签为月份，确保标签数量与months一致
plt.xticks(months, ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月'])

# 设置y轴从0开始
plt.ylim(bottom=200000, top=1100000)

# 显示网格
plt.grid(True)

# 显示图形
plt.show()
