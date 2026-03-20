import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# 中文支持（如需）
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 数据整理
data = {
    '车型': ['星愿', '海鸥', '秦PLUS', '宏光MINIEV', '小米SU7',
             '秦L', 'Model Y', '宋PLUS新能源', '理想L6', '熊猫'],
    '2025年3月': [32481, 33965, 27387, 39957, 29244, 21671, 48189, 26092, 0, 0],
    '2025年4月': [36119, 34005, 25557, 28990, 28585, 24394, 19984, 20668, 16755, 17831],
    '2025年5月': [38715, 31105, 29328, 29017, 28013, 25321, 24770, 24240, 18781, 17155],
}

df = pd.DataFrame(data)
df.set_index('车型', inplace=True)

# 设置基本参数
months = ['2025年3月', '2025年4月', '2025年5月']
colors = ['#a6cee3', '#1f78b4', '#084082']  # 蓝色渐变
bar_width = 0.25
x = np.arange(len(df))

# 创建图像
fig, ax = plt.subplots(figsize=(13, 7))
for i, month in enumerate(months):
    bars = ax.bar(x + i * bar_width, df[month], width=bar_width, label=month, color=colors[i], edgecolor='white')

    # 添加柱状图顶部数值标签
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, height + 100, f'{int(height)}',
                ha='center', va='bottom', fontsize=9, color='#333')

# 设置轴、标题、美化
ax.set_xlabel('车型', fontsize=12)
ax.set_ylabel('销量（辆）', fontsize=12)
ax.set_title('2025年3-5月新能源汽车销量对比（Top 10）', fontsize=16, fontweight='bold')
ax.set_xticks(x + bar_width)
ax.set_xticklabels(df.index, rotation=35, fontsize=10)
ax.grid(axis='y', linestyle='--', alpha=0.4)
ax.legend(title='月份', loc='upper right')
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
# 去除图框
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.show()
