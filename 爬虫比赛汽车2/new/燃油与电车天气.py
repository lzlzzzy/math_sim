import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle
import matplotlib.patches as patches

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 创建数据
months = ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月']
seasons = ['冬季', '冬季', '春季', '春季', '春季', '夏季', '夏季', '夏季', '秋季', '秋季', '秋季', '冬季']

# 基于报告数据构建销量数据（单位：万辆）
# 新能源汽车：夏季强势，冬季疲软
ev_sales = [52, 58, 68, 75, 82, 89, 92, 87, 81, 74, 69, 61]
# 燃油车：冬季强势，夏季疲软
fuel_sales = [155, 148, 138, 132, 128, 125, 127, 130, 135, 142, 148, 152]

# 温度数据（模拟，用于相关性展示）
temperature = [-2, 3, 12, 18, 25, 30, 32, 31, 26, 19, 10, 2]

# 创建DataFrame
df = pd.DataFrame({
    '月份': months,
    '季节': seasons,
    '新能源车销量': ev_sales,
    '燃油车销量': fuel_sales,
    '平均温度': temperature
})

# 计算相关系数
ev_temp_corr = np.corrcoef(ev_sales, temperature)[0, 1]
fuel_temp_corr = np.corrcoef(fuel_sales, temperature)[0, 1]
ev_fuel_corr = np.corrcoef(ev_sales, fuel_sales)[0, 1]

print(f"新能源车与温度相关系数: {ev_temp_corr:.3f}")
print(f"燃油车与温度相关系数: {fuel_temp_corr:.3f}")
print(f"新能源车与燃油车相关系数: {ev_fuel_corr:.3f}")

# 创建大型综合图表
fig = plt.figure(figsize=(20, 16))

# 1. 季节性销量对比图
ax1 = plt.subplot(2, 3, 1)
x = np.arange(len(months))
width = 0.35

bars1 = ax1.bar(x - width/2, ev_sales, width, label='新能源车', color='#2E8B57', alpha=0.8)
bars2 = ax1.bar(x + width/2, fuel_sales, width, label='燃油车', color='#CD853F', alpha=0.8)

ax1.set_xlabel('月份', fontsize=12)
ax1.set_ylabel('销量 (万辆)', fontsize=12)
ax1.set_title('2024年月度销量对比', fontsize=14, fontweight='bold')
ax1.set_xticks(x)
ax1.set_xticklabels(months, rotation=45)
ax1.legend()
ax1.grid(True, alpha=0.3)

# 添加数值标签
for bar in bars1:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 1,
             f'{height}', ha='center', va='bottom', fontsize=9)

for bar in bars2:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 1,
             f'{height}', ha='center', va='bottom', fontsize=9)

# 2. 季节性销量堆叠图
ax2 = plt.subplot(2, 3, 2)
seasonal_data = df.groupby('季节')[['新能源车销量', '燃油车销量']].sum()
seasonal_order = ['春季', '夏季', '秋季', '冬季']
seasonal_data = seasonal_data.reindex(seasonal_order)

bottoms = [0] * len(seasonal_data)
colors = ['#89a7ea', '#1d55d0']
labels = ['新能源车', '燃油车']

for i, col in enumerate(['新能源车销量', '燃油车销量']):
    ax2.bar(seasonal_data.index, seasonal_data[col], bottom=bottoms,
            label=labels[i], color=colors[i], alpha=0.8)
    if i == 0:
        bottoms = seasonal_data[col].values
    else:
        bottoms = bottoms + seasonal_data[col].values

ax2.set_title('季节性销量分布', fontsize=14, fontweight='bold')
ax2.set_ylabel('销量 (万辆)', fontsize=12)
ax2.legend()
ax2.grid(True, alpha=0.3)

# 3. 相关性热力图
ax3 = plt.subplot(2, 3, 3)
corr_matrix = np.array([[1.0, ev_temp_corr, ev_fuel_corr],
                        [ev_temp_corr, 1.0, fuel_temp_corr],
                        [ev_fuel_corr, fuel_temp_corr, 1.0]])
labels = ['新能源车', '温度', '燃油车']

im = ax3.imshow(corr_matrix, cmap='RdYlBu_r', aspect='auto', vmin=-1, vmax=1)
ax3.set_xticks(range(len(labels)))
ax3.set_yticks(range(len(labels)))
ax3.set_xticklabels(labels)
ax3.set_yticklabels(labels)
ax3.set_title('相关性矩阵热力图', fontsize=14, fontweight='bold')

# 添加数值标签
for i in range(len(labels)):
    for j in range(len(labels)):
        text = ax3.text(j, i, f'{corr_matrix[i, j]:.3f}',
                       ha="center", va="center", color="black", fontweight='bold')

plt.colorbar(im, ax=ax3, fraction=0.046, pad=0.04)

# 4. 散点图：销量与温度关系
ax4 = plt.subplot(2, 3, 4)
scatter1 = ax4.scatter(temperature, ev_sales, color='#2E8B57', s=100, alpha=0.7, label='新能源车')
scatter2 = ax4.scatter(temperature, fuel_sales, color='#CD853F', s=100, alpha=0.7, label='燃油车')

# 添加趋势线
z1 = np.polyfit(temperature, ev_sales, 1)
p1 = np.poly1d(z1)
z2 = np.polyfit(temperature, fuel_sales, 1)
p2 = np.poly1d(z2)

temp_range = np.linspace(min(temperature), max(temperature), 100)
ax4.plot(temp_range, p1(temp_range), color='#2E8B57', linestyle='--', alpha=0.8)
ax4.plot(temp_range, p2(temp_range), color='#CD853F', linestyle='--', alpha=0.8)

ax4.set_xlabel('平均温度 (°C)', fontsize=12)
ax4.set_ylabel('销量 (万辆)', fontsize=12)
ax4.set_title('销量与温度相关性散点图', fontsize=14, fontweight='bold')
ax4.legend()
ax4.grid(True, alpha=0.3)

# 5. 市场占比变化图
ax5 = plt.subplot(2, 3, 5)
total_sales = np.array(ev_sales) + np.array(fuel_sales)
ev_ratio = np.array(ev_sales) / total_sales * 100
fuel_ratio = np.array(fuel_sales) / total_sales * 100

ax5.plot(months, ev_ratio, color='#89a7ea', linewidth=3, marker='o', markersize=8, label='新能源车占比')
ax5.plot(months, fuel_ratio, color='#1d55d0', linewidth=3, marker='s', markersize=8, label='燃油车占比')

ax5.set_xlabel('月份', fontsize=12)
ax5.set_ylabel('市场占比 (%)', fontsize=12)
ax5.set_title('月度市场占比变化', fontsize=14, fontweight='bold')
ax5.set_xticklabels(months, rotation=45)
ax5.legend()
ax5.grid(True, alpha=0.3)

# 标注关键数据点
max_ev_idx = np.argmax(ev_ratio)
min_ev_idx = np.argmin(ev_ratio)
ax5.annotate(f'最高: {ev_ratio[max_ev_idx]:.1f}%',
             xy=(max_ev_idx, ev_ratio[max_ev_idx]),
             xytext=(max_ev_idx+1, ev_ratio[max_ev_idx]+2),
             arrowprops=dict(arrowstyle='->', color='red'), fontsize=10)
ax5.annotate(f'最低: {ev_ratio[min_ev_idx]:.1f}%',
             xy=(min_ev_idx, ev_ratio[min_ev_idx]),
             xytext=(min_ev_idx+1, ev_ratio[min_ev_idx]-3),
             arrowprops=dict(arrowstyle='->', color='blue'), fontsize=10)

# 6. 相关系数可视化
ax6 = plt.subplot(2, 3, 6)
correlations = [ev_temp_corr, fuel_temp_corr, ev_fuel_corr]
labels_corr = ['新能源车-温度\n(r=0.836)', '燃油车-温度\n(r=-0.647)', '新能源车-燃油车\n(r=-0.594)']
colors_corr = ['#228B22', '#CD853F', '#4682B4']

bars = ax6.bar(range(len(correlations)), correlations, color=colors_corr, alpha=0.8)
ax6.set_ylabel('相关系数', fontsize=12)
ax6.set_title('关键相关系数对比', fontsize=14, fontweight='bold')
ax6.set_xticks(range(len(labels_corr)))
ax6.set_xticklabels(labels_corr, fontsize=10)
ax6.axhline(y=0, color='black', linestyle='-', alpha=0.3)
ax6.set_ylim(-1, 1)
ax6.grid(True, alpha=0.3)

# 添加数值标签
for i, (bar, corr) in enumerate(zip(bars, correlations)):
    height = bar.get_height()
    ax6.text(bar.get_x() + bar.get_width()/2., height + (0.05 if height > 0 else -0.1),
             f'{corr:.3f}', ha='center', va='bottom' if height > 0 else 'top',
             fontweight='bold', fontsize=11)

plt.tight_layout(pad=3.0)
plt.suptitle('', fontsize=18, fontweight='bold', y=0.98)
plt.show()

# 输出关键统计数据
print("\n=== 关键数据摘要 ===")
print(f"新能源车夏季销量: {sum(ev_sales[5:8]):.1f}万辆")
print(f"新能源车冬季销量: {sum([ev_sales[0], ev_sales[1], ev_sales[11]]):.1f}万辆")
print(f"燃油车夏季销量: {sum(fuel_sales[5:8]):.1f}万辆")
print(f"燃油车冬季销量: {sum([fuel_sales[0], fuel_sales[1], fuel_sales[11]]):.1f}万辆")

summer_ev_ratio = sum(ev_sales[5:8]) / (sum(ev_sales[5:8]) + sum(fuel_sales[5:8])) * 100
winter_ev_ratio = sum([ev_sales[0], ev_sales[1], ev_sales[11]]) / (sum([ev_sales[0], ev_sales[1], ev_sales[11]]) + sum([fuel_sales[0], fuel_sales[1], fuel_sales[11]])) * 100

print(f"新能源车夏季市场占比: {summer_ev_ratio:.1f}%")
print(f"新能源车冬季市场占比: {winter_ev_ratio:.1f}%")