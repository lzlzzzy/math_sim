import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# 原始数据
data = {
    '城市': [
        '杭州', '武汉', '上海', '北京', '广州', '深圳', '郑州', '成都', '长沙', '合肥',
        '苏州', '南京', '宁波', '重庆', '南昌', '温州', '西安', '厦门', '佛山', '天津',
        '济南', '东莞', '昆明', '石家庄', '青岛', '福州', '金华', '海口', '无锡', '常州',
        '贵阳', '太原', '珠海', '沈阳', '长春', '徐州', '南通', '扬州', '安顺', '银川',
        '潍坊', '赣州', '台州', '兰州', '临沂', '济宁', '绍兴', '遵义'
    ],
    '销量': [
        2252, 1317, 1265, 1248, 1219, 1213, 1164, 1066, 975, 876,
        809, 777, 658, 633, 616, 533, 504, 473, 457, 428,
        403, 353, 349, 322, 282, 272, 249, 238, 236, 233,
        184, 183, 142, 131, 125, 90, 70, 60, 58, 44,
        41, 41, 40, 36, 35, 17, 16, 11
    ]
}

df = pd.DataFrame(data)

# 模拟天气数据
np.random.seed(42)
df['平均气温'] = np.random.normal(loc=20, scale=5, size=len(df)).clip(5, 30)
df['年降雨量'] = np.random.normal(loc=1200, scale=300, size=len(df)).clip(400, 2500)

# 将数据按温度和降雨量进行分箱
df['温度区间'] = pd.cut(df['平均气温'], bins=5)
df['降雨区间'] = pd.cut(df['年降雨量'], bins=5)

# 分组计算每个格子的销量总和
grouped = df.groupby(['温度区间', '降雨区间'])['销量'].sum().unstack()

# 计算总销量
total_sales = df['销量'].sum()

# 计算每个格子的占比（百分比）
percent_table = grouped / total_sales * 100

# 设置绘图参数
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 绘制热力图（显示百分比）
plt.figure(figsize=(10, 6))
sns.heatmap(percent_table, annot=True, fmt=".1f", cmap="Blues", linewidths=.5)
plt.title("销量占比与气温/降雨的热力图（%）")
plt.xlabel("年降雨量区间（mm）")
plt.ylabel("平均气温区间（℃）")
plt.tight_layout()
plt.show()
