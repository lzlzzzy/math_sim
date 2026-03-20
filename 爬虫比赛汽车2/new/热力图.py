import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# 创建相关系数矩阵数据
data = {
    "新能源汽车销量": [1.00, -0.23, 0.73, -0.41],
    "燃油车销量": [-0.23, 1.00, -0.19, -0.04],
    "夏季气温": [0.73, -0.19, 1.00, -0.33],
    "冬季气温": [-0.41, -0.04, -0.33, 1.00]
}

# 将数据转换为 DataFrame
df = pd.DataFrame(data, index=["新能源汽车销量", "燃油车销量", "夏季气温", "冬季气温"])
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
# 设置图形大小
plt.figure(figsize=(8, 6))

# 绘制热力图
sns.heatmap(df, annot=True, cmap="Blues", vmin=-1, vmax=1, square=True, linewidths=0.5, linecolor='white')

# 设置标题
plt.title("相关系数热力图")

# 显示图像
plt.show()
