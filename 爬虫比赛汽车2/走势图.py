import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# 数据
months = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]).reshape(-1, 1)
ev_sales = np.array([470749, 266949, 457764, 432998, 504335, 508350, 506497, 595425, 662666, 703306, 759542, 739797])
fuel_sales = np.array([705132, 667374, 686646, 648330, 756502, 762525, 759745, 822137, 913998, 1004959, 1039313, 1009695])
# 创建线性回归模型
models = {}
predictions = {}
for name, sales in zip(["ev", "fuel"], [ev_sales, fuel_sales]):
    model = LinearRegression()
    model.fit(months, sales)
    predictions[name] = model.predict(months)
    models[name] = model
# 计算标准差（衡量稳定性）
ev_std = np.std(ev_sales)
fuel_std = np.std(fuel_sales)
# 计算增长率（环比）
ev_growth = np.diff(ev_sales) / ev_sales[:-1] * 100
fuel_growth = np.diff(fuel_sales) / fuel_sales[:-1] * 100

# 计算决定系数（R²）
ev_r2 = models["ev"].score(months, ev_sales)
fuel_r2 = models["fuel"].score(months, fuel_sales)

# 计算残差
residuals_ev = ev_sales - predictions["ev"]
residuals_fuel = fuel_sales - predictions["fuel"]

# 绘图
fig, axs = plt.subplots(2, 2, figsize=(12, 10))

# 1. 销量趋势及回归线
axs[0, 0].plot(months, ev_sales, 'bo-', label='新能源汽车销量')
axs[0, 0].plot(months, predictions["ev"], 'r--', label='新能源汽车回归线')
axs[0, 0].plot(months, fuel_sales, 'gs-', label='燃油车销量')
axs[0, 0].plot(months, predictions["fuel"], 'orange', linestyle='dashed', label='燃油车回归线')
axs[0, 0].set_title("销量趋势及回归分析")
axs[0, 0].set_xlabel("月份")
axs[0, 0].set_ylabel("销量")
axs[0, 0].legend()
axs[0, 0].grid(True)

# 2. 增长率对比
axs[0, 1].plot(range(2, 13), ev_growth, 'bo-', label='新能源汽车环比增长率')
axs[0, 1].plot(range(2, 13), fuel_growth, 'gs-', label='燃油车环比增长率')
axs[0, 1].axhline(0, color='black', linestyle='dashed')
axs[0, 1].set_title("增长率对比")
axs[0, 1].set_xlabel("月份")
axs[0, 1].set_ylabel("增长率 (%)")
axs[0, 1].legend()
axs[0, 1].grid(True)

# 3. 残差分析
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
axs[1, 0].bar(months.flatten(), residuals_ev, color='blue', alpha=0.6, label='新能源汽车残差')
axs[1, 0].bar(months.flatten(), residuals_fuel, color='green', alpha=0.6, label='燃油车残差')
axs[1, 0].axhline(0, color='black', linestyle='dashed')
axs[1, 0].set_title("残差分析（偏差情况）")
axs[1, 0].set_xlabel("月份")
axs[1, 0].set_ylabel("残差")
axs[1, 0].legend()
axs[1, 0].grid(True)

# 4. 统计参数可视化
stats_text = f"新能源汽车：\n标准差 = {ev_std:.2f}\nR平方 = {ev_r2:.2f}\n\n燃油车：\n标准差 = {fuel_std:.2f}\nR平方 = {fuel_r2:.2f}"
axs[1, 1].text(0.5, 0.5, stats_text, fontsize=12, ha='center', va='center', bbox=dict(facecolor='lightgray', alpha=0.5))
axs[1, 1].axis("off")
axs[1, 1].set_title("统计参数对比")

plt.tight_layout()
plt.show()