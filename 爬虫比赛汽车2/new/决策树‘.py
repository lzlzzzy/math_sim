import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# 读取文件
df = pd.read_csv('111.csv')

# 提取用于聚类的列
features = [f"{i}.Q{i}" for i in range(6, 25)]
X = df[features].dropna()

# 标准化
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 肘部法则绘图
inertia = []
K_range = range(1, 10)
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    inertia.append(kmeans.inertia_)

plt.figure(figsize=(8, 5))
plt.plot(K_range, inertia, marker='o')
plt.title('肘部法则确定最佳聚类数')
plt.xlabel('聚类数 K')
plt.ylabel('簇内误差平方和')
plt.grid(True)
plt.show()
