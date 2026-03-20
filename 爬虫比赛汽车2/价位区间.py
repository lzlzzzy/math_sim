import pandas as pd
import matplotlib.pyplot as plt
import re

# 假设你已经加载了 Excel 数据到一个 DataFrame 中
# df = pd.read_excel("your_file.xlsx")

# 示例数据
data = [
    "7.98-17.58万", "6.98-8.58万", "2.49-4.39万", "12.98-18.98万", "21.59-29.99万",
    "3.28-9.99万", "16.58-25.98万", "17.98-26.98万", "9.98-13.98万", "24.98-32.98万",
    "9.98-13.98万", "9.98-12.98万", "6.98-9.88万", "10.28-14.28万", "24.99-35.49万",
    "14.99-20.79万", "7.98-10.38万", "46.98-56.98万", "32.99-44.99万", "9.68-11.98万",
    "13.58-17.58万", "25.90-32.90万", "24.98-30.98万", "11.98-14.78万", "13万"
]

# Step 1: 处理价格区间和单独的价格
def parse_price(price):
    # 先用正则提取价格的数字部分
    match = re.match(r"(\d+(\.\d+)?)-?(\d+(\.\d+)?)?万", price)
    if match:
        lower = float(match.group(1))  # 区间的下限
        upper = float(match.group(3)) if match.group(3) else lower  # 区间的上限
        return (lower + upper) / 2  # 返回区间的中位数
    else:
        # 处理单独的价格（比如 "13万"）
        match = re.match(r"(\d+(\.\d+)?)万", price)
        if match:
            return float(match.group(1))
        else:
            return None

# 将所有价格数据转换为中位数
prices = [parse_price(price) for price in data]

# Step 2: 将价格数据分组
bins = [0, 10, 25, 50, float('inf')]  # 定义价格区间
labels = ['10万以下', '10万到25万', '25万到50万', '50万以上']

# Step 3: 统计每个区间的数量
price_series = pd.Series(prices)
price_groups = pd.cut(price_series, bins=bins, labels=labels, right=False)

# 统计每个区间的频率
group_counts = price_groups.value_counts()

# Step 4: 计算每个区间的百分比
total_count = group_counts.sum()  # 计算总数量
group_percentages = (group_counts / total_count) * 100  # 计算百分比
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False
# Step 5: 绘制柱状图（百分比）
plt.figure(figsize=(8, 6))
group_percentages.sort_index().plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('价格区间分布 (百分比)')
plt.xlabel('价格区间')
plt.ylabel('百分比 (%)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
