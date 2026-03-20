import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib import rcParams

# 设置中文字体和图表样式
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
sns.set_style("whitegrid")
plt.style.use('seaborn-v0_8')
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
# 创建数据
# 经济型区间数据
economic_cars = {
    '车型': ['比亚迪海豚', '比亚迪元PLUS', '比亚迪秦PLUS', '比亚迪驱逐舰05', '比亚迪海鸥'],
    '价格': [10.28, 11.58, 12.98, 11.98, 7.38],
    '续航': [405, 430, 420, 410, 305],
    '快充时间': [40, 42, 38, 45, 48],
    '电池容量': [44.9, 50.1, 47.5, 46.2, 38.8],
    '车身体积': [2.15, 2.26, 2.31, 2.28, 1.98],
    '市场份额': [28.5, 24.2, 22.8, 15.6, 8.9]
}

# 中高端区间数据
premium_cars = {
    '车型': ['比亚迪汉EV', '比亚迪唐EV', '比亚迪海豹', '比亚迪护卫舰07', '比亚迪腾势D9', '比亚迪仰望U8', '比亚迪海狮07EV'],
    '价格': [22.98, 27.98, 20.98, 20.28, 32.98, 109.8, 18.98],
    '续航': [605, 565, 650, 510, 600, 465, 550],
    '快充时间': [25, 30, 28, 35, 32, 18, 33],
    '电池容量': [85.4, 86.4, 82.5, 71.8, 103.9, 49.05, 71.8],
    '车身体积': [2.89, 3.12, 2.76, 3.05, 3.68, 3.45, 2.95],
    '市场份额': [19.6, 16.8, 23.4, 15.7, 12.2, 2.8, 9.5]
}

# BLP弹性系数数据
elasticity_data = {
    '影响因素': ['价格弹性', '续航弹性', '快充弹性', '电池能量弹性', '体积弹性'],
    '经济型区间': [-2.15, 1.28, -0.31, 0.24, 0.08],
    '中高端区间': [-0.86, 0.94, -1.12, 0.78, 0.65]
}

# 转换为DataFrame
df_economic = pd.DataFrame(economic_cars)
df_premium = pd.DataFrame(premium_cars)
df_elasticity = pd.DataFrame(elasticity_data)

# 创建综合数据用于对比
df_economic['价格区间'] = '经济型(5-15万)'
df_premium['价格区间'] = '中高端(15万+)'
df_combined = pd.concat([df_economic, df_premium], ignore_index=True)

# 开始绘图
fig, axes = plt.subplots(2, 3, figsize=(20, 15), constrained_layout=True)
# 1. 弹性系数对比图（核心图表）
ax1 = axes[0, 0]
x = np.arange(len(df_elasticity['影响因素']))
width = 0.35

bars1 = ax1.bar(x - width/2, df_elasticity['经济型区间'], width,
                label='经济型区间', color='#FF6B6B', alpha=0.8)
bars2 = ax1.bar(x + width/2, df_elasticity['中高端区间'], width,
                label='中高端区间', color='#4ECDC4', alpha=0.8)

ax1.set_xlabel('影响因素', fontsize=12, fontweight='bold')
ax1.set_ylabel('弹性系数', fontsize=12, fontweight='bold')
ax1.set_title('BLP模型弹性系数对比\n（核心发现：不同价格区间关注重点差异巨大）',
              fontsize=14, fontweight='bold', pad=20)
ax1.set_xticks(x)
ax1.set_xticklabels(df_elasticity['影响因素'], rotation=45, ha='right')
ax1.legend()
ax1.grid(True, alpha=0.3)

# 添加数值标签
for bar in bars1:
    height = bar.get_height()
    ax1.annotate(f'{height:.2f}',
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3 if height > 0 else -15),
                textcoords="offset points",
                ha='center', va='bottom' if height > 0 else 'top',
                fontweight='bold')

for bar in bars2:
    height = bar.get_height()
    ax1.annotate(f'{height:.2f}',
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3 if height > 0 else -15),
                textcoords="offset points",
                ha='center', va='bottom' if height > 0 else 'top',
                fontweight='bold')

# 2. 价格vs市场份额散点图
ax2 = axes[0, 1]
scatter1 = ax2.scatter(df_economic['价格'], df_economic['市场份额'],
                      s=150, alpha=0.7, color='#FF6B6B', label='经济型区间')
scatter2 = ax2.scatter(df_premium['价格'], df_premium['市场份额'],
                      s=150, alpha=0.7, color='#4ECDC4', label='中高端区间')

ax2.set_xlabel('价格（万元）', fontsize=12, fontweight='bold')
ax2.set_ylabel('市场份额（%）', fontsize=12, fontweight='bold')
ax2.set_title('价格与市场份额关系\n（经济型：高度价格敏感）', fontsize=14, fontweight='bold')
ax2.legend()
ax2.grid(True, alpha=0.3)

# 3. 续航里程分布对比
ax3 = axes[0, 2]
ax3.hist([df_economic['续航'], df_premium['续航']],
         bins=8, alpha=0.7, label=['经济型区间', '中高端区间'],
         color=['#FF6B6B', '#4ECDC4'])
ax3.set_xlabel('续航里程（km）', fontsize=12, fontweight='bold')
ax3.set_ylabel('车型数量', fontsize=12, fontweight='bold')
ax3.set_title('续航里程分布对比\n（两区间都重视续航）', fontsize=14, fontweight='bold')
ax3.legend()
ax3.grid(True, alpha=0.3)

# 4. 雷达图：不同区间关注点对比
ax4 = fig.add_subplot(2, 3, 4, projection='polar')

# 准备雷达图数据（取绝对值用于展示）
categories = ['价格敏感度', '续航重要性', '快充需求', '电池技术', '空间需求']
economic_values = [2.15, 1.28, 0.31, 0.24, 0.08]
premium_values = [0.86, 0.94, 1.12, 0.78, 0.65]

# 计算角度
angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()
angles += angles[:1]  # 闭合图形

economic_values += economic_values[:1]
premium_values += premium_values[:1]

ax4.plot(angles, economic_values, 'o-', linewidth=2, label='经济型区间', color='#FF6B6B')
ax4.fill(angles, economic_values, alpha=0.25, color='#FF6B6B')
ax4.plot(angles, premium_values, 'o-', linewidth=2, label='中高端区间', color='#4ECDC4')
ax4.fill(angles, premium_values, alpha=0.25, color='#4ECDC4')

ax4.set_xticks(angles[:-1])
ax4.set_xticklabels(categories)
ax4.set_title('消费者关注点雷达图\n（弹性系数绝对值）', fontsize=14, fontweight='bold', pad=20)
ax4.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))

# 5. 弹性差异倍数图
ax5 = axes[1, 1]
differences = []
for i in range(len(df_elasticity)):
    if df_elasticity['经济型区间'][i] != 0:
        diff = abs(df_elasticity['中高端区间'][i] / df_elasticity['经济型区间'][i])
    else:
        diff = abs(df_elasticity['中高端区间'][i]) * 10  # 对于接近0的值
    differences.append(diff)

bars = ax5.bar(df_elasticity['影响因素'], differences,
               color=['#FF9999', '#66B2FF', '#99FF99', '#FFB366', '#FF99FF'], alpha=0.8)
ax5.set_xlabel('影响因素', fontsize=12, fontweight='bold')
ax5.set_ylabel('差异倍数', fontsize=12, fontweight='bold')
ax5.set_title('两区间弹性差异倍数\n（体积差异最大：8.1倍）', fontsize=14, fontweight='bold')
ax5.set_xticklabels(df_elasticity['影响因素'], rotation=45, ha='right')
ax5.grid(True, alpha=0.3)

# 添加数值标签
for bar, diff in zip(bars, differences):
    height = bar.get_height()
    ax5.annotate(f'{diff:.1f}x',
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3),
                textcoords="offset points",
                ha='center', va='bottom',
                fontweight='bold')

# 6. 综合特征对比箱线图
ax6 = axes[1, 2]
features_to_plot = ['价格', '续航', '快充时间', '电池容量', '车身体积']
box_data = []
labels = []

for feature in features_to_plot:
    box_data.extend([df_economic[feature].values, df_premium[feature].values])
    labels.extend([f'{feature}\n(经济型)', f'{feature}\n(中高端)'])

# 创建不同特征的箱线图（标准化后）
normalized_data = []
for i, data in enumerate(box_data):
    # 简单标准化到0-1范围
    min_val, max_val = np.min(data), np.max(data)
    if max_val != min_val:
        normalized = (data - min_val) / (max_val - min_val)
    else:
        normalized = np.ones_like(data) * 0.5
    normalized_data.append(normalized)

bp = ax6.boxplot(normalized_data, labels=labels, patch_artist=True)
for i, patch in enumerate(bp['boxes']):
    if i % 2 == 0:
        patch.set_facecolor('#FF6B6B')
        patch.set_alpha(0.7)
    else:
        patch.set_facecolor('#4ECDC4')
        patch.set_alpha(0.7)

ax6.set_xlabel('特征对比', fontsize=12, fontweight='bold')
ax6.set_ylabel('标准化数值', fontsize=12, fontweight='bold')
ax6.set_title('车型特征分布对比\n（标准化后）', fontsize=14, fontweight='bold')
ax6.tick_params(axis='x', rotation=45)
ax6.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# 打印关键统计信息
print("="*60)
print("BLP模型分析关键发现")
print("="*60)
print(f"1. 价格敏感度差异：经济型区间是中高端区间的 {abs(-2.15/-0.86):.1f} 倍")
print(f"2. 空间需求差异：中高端区间是经济型区间的 {0.65/0.08:.1f} 倍")
print(f"3. 快充需求差异：中高端区间是经济型区间的 {1.12/0.31:.1f} 倍")
print(f"4. 续航重要性：两区间都重视，经济型相对更高 ({1.28:.2f} vs {0.94:.2f})")
print("="*60)

# 创建数据表格展示
print("\n经济型区间车型数据：")
print(df_economic.to_string(index=False))
print("\n中高端区间车型数据：")
print(df_premium.to_string(index=False))
print("\nBLP弹性系数对比：")
print(df_elasticity.to_string(index=False))
