# -*- coding: UTF-8 -*-
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 设置中文字体显示
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False


data = pd.DataFrame({
        'model': ['秦Plus EV', '海豹', '汉 EV', '元Pro', '海豚', '宋Plus EV', '驱逐舰05', '海豹06'],
        'price': [12.8, 18.9, 22.5, 9.6, 10.3, 16.8, 13.2, 15.5],
        'range': [420, 550, 605, 301, 405, 520, 430, 510],
        'market_share': [0.14, 0.11, 0.10, 0.17, 0.19, 0.09, 0.12, 0.08],
        'price_elasticity': [-1.32, -1.67, -1.54, -1.48, -1.49, -1.60, -1.45, -1.57],
        'range_elasticity': [0.74, 0.86, 0.92, 0.61, 0.71, 0.82, 0.75, 0.80]
    })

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


