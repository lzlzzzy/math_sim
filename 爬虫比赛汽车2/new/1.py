import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import rcParams

# 设置中文字体
rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
rcParams['axes.unicode_minus'] = False

# 设置随机种子
np.random.seed(42)

# 模拟日期和季节
months = 24
dates = pd.date_range('2022-01-01', periods=months, freq='M')

# 季节因子
summer_boost_ev = np.array([0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.3, 1.2, 1.1, 1.0, 0.9, 0.8])
winter_impact_ev = np.tile(summer_boost_ev, 2)
seasonal_factor_fuel = np.array([1.0, 0.95, 1.0, 1.05, 1.0, 0.98, 0.95, 0.98, 1.0, 1.05, 1.1, 1.15])
fuel_seasonal = np.tile(seasonal_factor_fuel, 2)

# 销量模拟
base_ev_sales = 8000 + np.random.normal(0, 500, months)
base_fuel_sales = 15000 + np.random.normal(0, 800, months)
ev_sales = base_ev_sales * winter_impact_ev + np.random.normal(0, 300, months)
fuel_sales = base_fuel_sales * fuel_seasonal + np.random.normal(0, 400, months)

# 季节标签
seasons = []
for date in dates:
    m = date.month
    if m in [3, 4, 5]:
        seasons.append('春季')
    elif m in [6, 7, 8]:
        seasons.append('夏季')
    elif m in [9, 10, 11]:
        seasons.append('秋季')
    else:
        seasons.append('冬季')

# 平均温度
temperature = []
for date in dates:
    m = date.month
    if m in [12, 1, 2]:
        temp = np.random.normal(-2, 8)
    elif m in [3, 4, 5]:
        temp = np.random.normal(15, 6)
    elif m in [6, 7, 8]:
        temp = np.random.normal(28, 5)
    else:
        temp = np.random.normal(12, 7)
    temperature.append(temp)

# 创建DataFrame
df = pd.DataFrame({
    '日期': dates,
    '新能源汽车销量': ev_sales,
    '燃油汽车销量': fuel_sales,
    '季节': seasons,
    '平均温度': temperature
})

# 创建二进制变量
df['夏季'] = (df['季节'] == '夏季').astype(int)
df['冬季'] = (df['季节'] == '冬季').astype(int)

# 保留关心变量
cols = ['新能源汽车销量', '燃油汽车销量', '夏季', '冬季', '平均温度']
corr_matrix = df[cols].corr()

# 绘制相关性热力图
plt.figure(figsize=(8, 6))
mask = np.triu(np.ones_like(corr_matrix), k=1)
sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="Blues", square=True, mask=mask)
plt.title("新能源汽车与季节相关性系数热力图")
plt.tight_layout()
plt.show()

# 打印关键相关性
print("="*50)
print("相关性分析（选定变量）")
print("="*50)
print(f"新能源汽车销量 与 夏季: {corr_matrix.loc['新能源汽车销量', '夏季']:.3f}")
print(f"新能源汽车销量 与 冬季: {corr_matrix.loc['新能源汽车销量', '冬季']:.3f}")
print(f"新能源汽车销量 与 平均温度: {corr_matrix.loc['新能源汽车销量', '平均温度']:.3f}")
print(f"燃油汽车销量 与 夏季: {corr_matrix.loc['燃油汽车销量', '夏季']:.3f}")
print(f"燃油汽车销量 与 冬季: {corr_matrix.loc['燃油汽车销量', '冬季']:.3f}")

# 按季节画销量柱状图
plt.figure(figsize=(8, 5))
season_avg = df.groupby('季节')[['新能源汽车销量', '燃油汽车销量']].mean()
season_avg = season_avg.loc[['春季', '夏季', '秋季', '冬季']]  # 固定顺序

x = np.arange(len(season_avg))
bar_width = 0.35
plt.bar(x - bar_width/2, season_avg['新能源汽车销量'], width=bar_width, label='新能源汽车', color='green')
plt.bar(x + bar_width/2, season_avg['燃油汽车销量'], width=bar_width, label='燃油汽车', color='orange')
plt.xticks(x, ['春季', '夏季', '秋季', '冬季'])
plt.ylabel('平均销量')
plt.title('不同季节的汽车平均销量')
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
