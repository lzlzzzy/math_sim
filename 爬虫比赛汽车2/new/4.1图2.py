import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 整理数据：车型、价格区间、每月销量
car_data = [
    {'车型': '星愿', '价格_min': 6.88, '价格_max': 9.78, '2025年3月': 32481, '2025年4月': 36119, '2025年5月': 38715},
    {'车型': '海鸥', '价格_min': 6.98, '价格_max': 8.58, '2025年3月': 33965, '2025年4月': 34005, '2025年5月': 31105},
    {'车型': '秦PLUS', '价格_min': 7.98, '价格_max': 17.98, '2025年3月': 27387, '2025年4月': 25557, '2025年5月': 29328},
    {'车型': '宏光MINIEV', '价格_min': 3.28, '价格_max': 9.99, '2025年3月': 39957, '2025年4月': 28990,
     '2025年5月': 29017},
    {'车型': '小米SU7', '价格_min': 21.59, '价格_max': 29.99, '2025年3月': 29244, '2025年4月': 28585,
     '2025年5月': 28013},
    {'车型': '秦L', '价格_min': 9.98, '价格_max': 15.38, '2025年3月': 21671, '2025年4月': 24394, '2025年5月': 25321},
    {'车型': 'Model Y', '价格_min': 26.35, '价格_max': 31.35, '2025年3月': 48189, '2025年4月': 19984,
     '2025年5月': 24770},
    {'车型': '宋PLUS新能源', '价格_min': 13.58, '价格_max': 18.08, '2025年3月': 26092, '2025年4月': 20668,
     '2025年5月': 24240},
    {'车型': '理想L6', '价格_min': 24.98, '价格_max': 27.98, '2025年3月': 0, '2025年4月': 16755, '2025年5月': 18781},
    {'车型': '熊猫', '价格_min': 2.99, '价格_max': 5.39, '2025年3月': 0, '2025年4月': 17831, '2025年5月': 17155},
]

# 转换为 DataFrame
df = pd.DataFrame(car_data)
df['平均售价'] = (df['价格_min'] + df['价格_max']) / 2

# 计算每月销售额（万元）
for month in ['2025年3月', '2025年4月', '2025年5月']:
    df[f'{month}_销售额'] = df[month] * df['平均售价']

# 准备画图数据
plot_df = df[['车型', '2025年3月_销售额', '2025年4月_销售额', '2025年5月_销售额']].set_index('车型')

# 排序以突出重点（如按5月销售额排序）
plot_df = plot_df.sort_values(by='2025年5月_销售额', ascending=False)

# 设置参数
bar_width = 0.25
x = np.arange(len(plot_df))
colors = ['#a6cee3', '#1f78b4', '#084082']
months = ['2025年3月', '2025年4月', '2025年5月']

# 绘图
fig, ax = plt.subplots(figsize=(14, 7))
for i, month in enumerate(months):
    values = plot_df[f'{month}_销售额']
    bars = ax.bar(x + i * bar_width, values, width=bar_width, label=month, color=colors[i], edgecolor='white')

    # 添加亿元标签
    for bar in bars:
        height = bar.get_height()
        if height > 0:
            ax.text(bar.get_x() + bar.get_width() / 2, height + 800, f'{height / 10000:.1f}亿',
                    ha='center', va='bottom', fontsize=9)

# 图像美化
ax.set_title('2025年3-5月新能源汽车销售额估算对比（按车型）', fontsize=16, fontweight='bold')
ax.set_ylabel('销售额（万元）', fontsize=12)
ax.set_xlabel('车型', fontsize=12)
ax.set_xticks(x + bar_width)
ax.set_xticklabels(plot_df.index, rotation=35)
ax.grid(axis='y', linestyle='--', alpha=0.3)
ax.legend(title='月份', loc='upper right')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 整理数据：车型、价格区间、每月销量
car_data = [
    {'车型': '星愿', '价格_min': 6.88, '价格_max': 9.78, '2025年3月': 32481, '2025年4月': 36119, '2025年5月': 38715},
    {'车型': '海鸥', '价格_min': 6.98, '价格_max': 8.58, '2025年3月': 33965, '2025年4月': 34005, '2025年5月': 31105},
    {'车型': '秦PLUS', '价格_min': 7.98, '价格_max': 17.98, '2025年3月': 27387, '2025年4月': 25557, '2025年5月': 29328},
    {'车型': '宏光MINIEV', '价格_min': 3.28, '价格_max': 9.99, '2025年3月': 39957, '2025年4月': 28990,
     '2025年5月': 29017},
    {'车型': '小米SU7', '价格_min': 21.59, '价格_max': 29.99, '2025年3月': 29244, '2025年4月': 28585,
     '2025年5月': 28013},
    {'车型': '秦L', '价格_min': 9.98, '价格_max': 15.38, '2025年3月': 21671, '2025年4月': 24394, '2025年5月': 25321},
    {'车型': 'Model Y', '价格_min': 26.35, '价格_max': 31.35, '2025年3月': 48189, '2025年4月': 19984,
     '2025年5月': 24770},
    {'车型': '宋PLUS新能源', '价格_min': 13.58, '价格_max': 18.08, '2025年3月': 26092, '2025年4月': 20668,
     '2025年5月': 24240},
    {'车型': '理想L6', '价格_min': 24.98, '价格_max': 27.98, '2025年3月': 0, '2025年4月': 16755, '2025年5月': 18781},
    {'车型': '熊猫', '价格_min': 2.99, '价格_max': 5.39, '2025年3月': 0, '2025年4月': 17831, '2025年5月': 17155},
]

# 转换为 DataFrame
df = pd.DataFrame(car_data)
df['平均售价'] = (df['价格_min'] + df['价格_max']) / 2

# 计算每月销售额（万元）
for month in ['2025年3月', '2025年4月', '2025年5月']:
    df[f'{month}_销售额'] = df[month] * df['平均售价']

# 准备画图数据
plot_df = df[['车型', '2025年3月_销售额', '2025年4月_销售额', '2025年5月_销售额']].set_index('车型')

# 排序以突出重点（如按5月销售额排序）
plot_df = plot_df.sort_values(by='2025年5月_销售额', ascending=False)

# 设置参数
bar_width = 0.25
x = np.arange(len(plot_df))
colors = ['#a6cee3', '#1f78b4', '#084082']
months = ['2025年3月', '2025年4月', '2025年5月']

# 绘图
fig, ax = plt.subplots(figsize=(14, 7))
for i, month in enumerate(months):
    values = plot_df[f'{month}_销售额']
    bars = ax.bar(x + i * bar_width, values, width=bar_width, label=month, color=colors[i], edgecolor='white')

    # 添加亿元标签
    for bar in bars:
        height = bar.get_height()
        if height > 0:
            ax.text(bar.get_x() + bar.get_width() / 2, height + 800, f'{height / 10000:.1f}亿',
                    ha='center', va='bottom', fontsize=9)

# 图像美化
ax.set_title('2025年3-5月新能源汽车销售额估算对比（按车型）', fontsize=16, fontweight='bold')
ax.set_ylabel('销售额（万元）', fontsize=12)
ax.set_xlabel('车型', fontsize=12)
ax.set_xticks(x + bar_width)
ax.set_xticklabels(plot_df.index, rotation=35)
ax.grid(axis='y', linestyle='--', alpha=0.3)
ax.legend(title='月份', loc='upper right')

# 去除多余边框
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.show()

# 去除多余边框
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.show()
