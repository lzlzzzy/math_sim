import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 设置中文字体和图表样式
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
sns.set_style("whitegrid")
plt.style.use('seaborn-v0_8')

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

df_economic['价格区间'] = '经济型(5-15万)'
df_premium['价格区间'] = '中高端(15万+)'
df_combined = pd.concat([df_economic, df_premium], ignore_index=True)

# 蓝色系调色
color1 = '#5DADE2'  # 浅蓝
color2 = '#2980B9'  # 深蓝
color3 = '#85C1E9'  # 次浅蓝

# 绘图区域
fig, axes = plt.subplots(2, 3, figsize=(16, 12), constrained_layout=True)

# 1. 弹性系数对比
ax1 = axes[0, 0]
x = np.arange(len(df_elasticity['影响因素']))
width = 0.35
bars1 = ax1.bar(x - width/2, df_elasticity['经济型区间'], width, label='经济型区间', color=color1, alpha=0.8)
bars2 = ax1.bar(x + width/2, df_elasticity['中高端区间'], width, label='中高端区间', color=color2, alpha=0.8)
ax1.set_xticks(x)
ax1.set_xticklabels(df_elasticity['影响因素'], rotation=45, ha='right')
ax1.set_xlabel('影响因素', fontsize=12, fontweight='bold')
ax1.set_ylabel('弹性系数', fontsize=12, fontweight='bold')
ax1.set_title('BLP模型弹性系数对比', fontsize=14, fontweight='bold')
ax1.legend()
ax1.grid(True, alpha=0.3)
for bar in bars1:
    ax1.annotate(f'{bar.get_height():.2f}', (bar.get_x()+bar.get_width()/2, bar.get_height()),
                 ha='center', va='bottom' if bar.get_height() > 0 else 'top', fontsize=9)
for bar in bars2:
    ax1.annotate(f'{bar.get_height():.2f}', (bar.get_x()+bar.get_width()/2, bar.get_height()),
                 ha='center', va='bottom' if bar.get_height() > 0 else 'top', fontsize=9)

# 2. 价格 vs 市场份额
ax2 = axes[0, 1]
ax2.scatter(df_economic['价格'], df_economic['市场份额'], s=100, color=color1, alpha=0.7, label='经济型')
ax2.scatter(df_premium['价格'], df_premium['市场份额'], s=100, color=color2, alpha=0.7, label='中高端')
ax2.set_xlabel('价格（万元）', fontsize=12, fontweight='bold')
ax2.set_ylabel('市场份额（%）', fontsize=12, fontweight='bold')
ax2.set_title('价格与市场份额', fontsize=14, fontweight='bold')
ax2.legend()
ax2.grid(True, alpha=0.3)

# 3. 续航分布
ax3 = axes[0, 2]
ax3.hist([df_economic['续航'], df_premium['续航']], bins=6, color=[color1, color2], alpha=0.7, label=['经济型', '中高端'])
ax3.set_xlabel('续航（km）', fontsize=12, fontweight='bold')
ax3.set_ylabel('车型数量', fontsize=12, fontweight='bold')
ax3.set_title('续航分布对比', fontsize=14, fontweight='bold')
ax3.legend()
ax3.grid(True, alpha=0.3)

# 4. 雷达图
ax4 = fig.add_subplot(2, 3, 4, projection='polar')
categories = ['价格敏感度', '续航重要性', '快充需求', '电池技术', '空间需求']
angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False).tolist()
angles += angles[:1]
eco_vals = [abs(x) for x in df_elasticity['经济型区间'].tolist()] + [abs(df_elasticity['经济型区间'][0])]
pre_vals = [abs(x) for x in df_elasticity['中高端区间'].tolist()] + [abs(df_elasticity['中高端区间'][0])]
ax4.plot(angles, eco_vals, 'o-', label='经济型', color=color1)
ax4.fill(angles, eco_vals, alpha=0.25, color=color1)
ax4.plot(angles, pre_vals, 'o-', label='中高端', color=color2)
ax4.fill(angles, pre_vals, alpha=0.25, color=color2)
ax4.set_xticks(angles[:-1])
ax4.set_xticklabels(categories, fontsize=10)
ax4.set_title('关注点雷达图', fontsize=14, fontweight='bold')
ax4.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))

# 5. 差异倍数图
ax5 = axes[1, 1]
diffs = []
for i in range(len(df_elasticity)):
    eco = df_elasticity['经济型区间'][i]
    pre = df_elasticity['中高端区间'][i]
    diff = abs(pre/eco) if eco != 0 else abs(pre) * 10
    diffs.append(diff)
bars = ax5.bar(df_elasticity['影响因素'], diffs, color=color3, alpha=0.8)
ax5.set_xlabel('影响因素', fontsize=12, fontweight='bold')
ax5.set_ylabel('差异倍数', fontsize=12, fontweight='bold')
ax5.set_title('弹性差异倍数', fontsize=14, fontweight='bold')
ax5.set_xticklabels(df_elasticity['影响因素'], rotation=45, ha='right')
for bar, val in zip(bars, diffs):
    ax5.annotate(f'{val:.1f}x', (bar.get_x()+bar.get_width()/2, bar.get_height()),
                 ha='center', va='bottom', fontsize=9)
ax5.grid(True, alpha=0.3)

# 6. 箱线图
ax6 = axes[1, 2]
features = ['价格', '续航', '快充时间', '电池容量', '车身体积']
data = []
labels = []
for f in features:
    data.append((df_economic[f] - df_economic[f].min()) / (df_economic[f].max() - df_economic[f].min()))
    labels.append(f'{f}\n经济型')
    data.append((df_premium[f] - df_premium[f].min()) / (df_premium[f].max() - df_premium[f].min()))
    labels.append(f'{f}\n中高端')

bp = ax6.boxplot(data, labels=labels, patch_artist=True)
for i, patch in enumerate(bp['boxes']):
    patch.set_facecolor(color1 if i % 2 == 0 else color2)
    patch.set_alpha(0.7)

ax6.set_title('车型特征对比（标准化）', fontsize=14, fontweight='bold')
ax6.set_ylabel('标准化数值', fontsize=12)
ax6.tick_params(axis='x', rotation=45)
ax6.grid(True, alpha=0.3)
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
plt.tight_layout()
plt.show()
