import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# 数据
months = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]).reshape(-1, 1)
ev_sales = np.array([470749, 266949, 457764, 432998, 504335, 508350, 506497, 595425, 662666, 703306, 759542, 739797])
fuel_sales = np.array([705132, 667374, 686646, 648330, 756502, 762525, 759745, 822137, 913998, 1004959, 1039313, 1009695])
# 创建线性回归模型
ev_model = LinearRegression()
ev_model.fit(months, ev_sales)
# 预测新能源汽车的销售趋势
ev_sales_pred = ev_model.predict(months)
# 创建线性回归模型（燃油车）
fuel_model = LinearRegression()
fuel_model.fit(months, fuel_sales)

# 预测燃油车的销售趋势
fuel_sales_pred = fuel_model.predict(months)

# 绘制折线图
plt.figure(figsize=(10, 6))

# 绘制新能源汽车销售数据及回归线
plt.plot(months, ev_sales, color='blue', marker='o', label='新能源汽车销售数据')
plt.plot(months, ev_sales_pred, color='red', label='新能源汽车回归线')

# 绘制燃油车销售数据及回归线
plt.plot(months, fuel_sales, color='green', marker='s', label='燃油车销售数据')
plt.plot(months, fuel_sales_pred, color='orange', label='燃油车回归线')

# 显示回归方程
ev_slope = ev_model.coef_[0]  # 新能源车回归线的斜率
ev_intercept = ev_model.intercept_  # 新能源车回归线的截距
fuel_slope = fuel_model.coef_[0]  # 燃油车回归线的斜率
fuel_intercept = fuel_model.intercept_  # 燃油车回归线的截距

equation_text_ev = f"新能源汽车回归方程: 销量 = {ev_intercept:.2f} + {ev_slope:.2f} * 月份"
equation_text_fuel = f"燃油车回归方程: 销量 = {fuel_intercept:.2f} + {fuel_slope:.2f} * 月份"

# 在图中显示回归方程
plt.text(1, 1000000, equation_text_ev, fontsize=12, color='blue')
plt.text(1, 650000, equation_text_fuel, fontsize=12, color='green')
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
# 设置图表标题和标签
plt.title('12个月电车与燃油车销售回归分析')
plt.xlabel('月份')
plt.ylabel('销量')
plt.legend()
plt.grid(True)

# 显示图表
plt.show()
