import pandas as pd
import numpy as np
from scipy.optimize import minimize
import matplotlib.pyplot as plt

# 模拟数据（比亚迪8个车型）
data = pd.DataFrame({
    'model': ['秦Plus EV', '海豹', '汉 EV', '元Pro', '海豚', '宋Plus EV', '驱逐舰05', '海豹06'],
    'price': [12.8, 18.9, 22.5, 9.6, 10.3, 16.8, 13.2, 15.5],
    'range': [420, 550, 605, 301, 405, 520, 430, 510],
    'market_share': [0.14, 0.11, 0.10, 0.17, 0.19, 0.09, 0.12, 0.08]
})
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
# 计算外部市场份额
s0 = 1 - data['market_share'].sum()

# 构造 ln(s_j) - ln(s_0)
data['log_share_diff'] = np.log(data['market_share']) - np.log(s0)

# 特征变量归一化处理
X = data[['price', 'range']]
X = (X - X.mean()) / X.std()
y = data['log_share_diff']

# 拟合函数
def objective(beta):
    y_hat = X @ beta
    return np.sum((y - y_hat) ** 2)

# 初始猜测
beta_init = np.array([-1.0, 0.5])
result = minimize(objective, beta_init, method='L-BFGS-B')
price_elasticity, range_elasticity = result.x

# 输出估计系数
print(f"估计的价格弹性: {price_elasticity:.2f}")
print(f"估计的续航弹性: {range_elasticity:.2f}")

# 为每一车型生成弹性（估计值 + 可视化）
data['price_elasticity'] = price_elasticity
data['range_elasticity'] = range_elasticity

# 打印完整表格
print(data[['model', 'price', 'range', 'market_share', 'price_elasticity', 'range_elasticity']])

# 可视化 1：弹性柱状图
fig, ax = plt.subplots(figsize=(10, 5))
bar_width = 0.35
index = np.arange(len(data))

ax.bar(index, data['price_elasticity'], bar_width, label='价格弹性', color='tomato')
ax.bar(index + bar_width, data['range_elasticity'], bar_width, label='续航弹性', color='skyblue')

ax.set_xlabel('车型')
ax.set_ylabel('弹性值')
ax.set_title('比亚迪各车型的价格与续航弹性')
ax.set_xticks(index + bar_width / 2)
ax.set_xticklabels(data['model'], rotation=45)
ax.legend()
plt.tight_layout()
plt.show()

# 可视化 2：价格 vs 市场份额 散点图
plt.figure(figsize=(8, 5))
plt.scatter(data['price'], data['market_share'], color='green', s=100)
for i, row in data.iterrows():
    plt.text(row['price'] + 0.2, row['market_share'], row['model'], fontsize=8)
plt.xlabel("价格（万元）")
plt.ylabel("市场份额")
plt.title("价格与市场份额关系图（比亚迪车型）")
plt.grid(True)
plt.tight_layout()
plt.show()
