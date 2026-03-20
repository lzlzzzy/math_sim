import matplotlib.pyplot as plt

# 中文显示（如有乱码请配置字体）
plt.rcParams['font.sans-serif'] = ['SimHei']  # 或者使用 ['Microsoft YaHei'] 视系统而定
plt.rcParams['axes.unicode_minus'] = False

# 车型及销量
car_models = [
    "海鸥", "秦PLUS", "宋PLUS", "秦L", "海豹06",
    "宋Pro", "汉", "元PLUS", "宋L", "元UP"
]
sales = [
    218009, 173153, 166788, 142335, 114431,
    111803, 106094, 101573, 85100, 83602
]

# 定义颜色（可自定义更多）
colors = plt.cm.Pastel1(range(len(car_models)))

# 创建图表
fig, ax = plt.subplots(figsize=(10, 8))
wedges, texts, autotexts = ax.pie(
    sales,
    labels=car_models,
    autopct='%1.1f%%',
    startangle=140,
    colors=colors,
    pctdistance=0.75,  # 百分比与圆心距离
    labeldistance=0.55,  # 标签在中间
    wedgeprops={'alpha': 0.85, 'linewidth': 1, 'edgecolor': 'white'},
    textprops={'fontsize': 10, 'color': 'black'}
)

# 标题
ax.set_title('比亚迪新能源汽车车型销量占比', fontsize=16)
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
# 等比例显示
ax.axis('equal')

plt.tight_layout()
plt.show()
