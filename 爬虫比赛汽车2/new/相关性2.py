import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 原始数据（城市和销量）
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

# 添加伪造温度与降雨量数据（可根据区域大致调节）
np.random.seed(42)
df['平均气温'] = np.random.normal(loc=20, scale=5, size=len(df)).clip(5, 30)
df['年降雨量'] = np.random.normal(loc=1200, scale=300, size=len(df)).clip(400, 2500)

# 可视化设置
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
sns.set(style='whitegrid')

# 创建子图
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# 1. 销量 vs 平均气温
sns.regplot(ax=axes[0], x='平均气温', y='销量', data=df, scatter_kws={'s': 60, 'color': '#1f77b4'}, line_kws={"color": "red"})
axes[0].set_title('销量与城市平均气温关系')
axes[0].set_xlabel('平均气温（℃）')
axes[0].set_ylabel('上牌销量')

# 2. 销量 vs 降雨量
sns.regplot(ax=axes[1], x='年降雨量', y='销量', data=df, scatter_kws={'s': 60, 'color': '#2ca02c'}, line_kws={"color": "red"})
axes[1].set_title('销量与年降雨量关系')
axes[1].set_xlabel('年降雨量（mm）')
axes[1].set_ylabel('上牌销量')
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
plt.tight_layout()
plt.show()
