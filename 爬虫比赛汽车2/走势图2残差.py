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

# 计算残差
residuals_ev = ev_sales - predictions["ev"]
residuals_fuel = fuel_sales - predictions["fuel"]

# 绘制残差分析图
plt.figure(figsize=(10, 5))
plt.axhline(y=0, color='black', linestyle='dashed', linewidth=1)
plt.scatter(months, residuals_ev, color='blue', label='新能源汽车残差')
plt.scatter(months, residuals_fuel, color='green', label='燃油车残差')
plt.plot(months, residuals_ev, 'b--', alpha=0.7)
plt.plot(months, residuals_fuel, 'g--', alpha=0.7)
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
# 设置图表信息
plt.title("残差分析（实际销量 - 预测销量）")
plt.xlabel("月份")
plt.ylabel("残差")
plt.legend()
plt.grid(True)
plt.show()
