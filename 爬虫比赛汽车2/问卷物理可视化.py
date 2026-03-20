import pandas as pd
import matplotlib.pyplot as plt
import os

# 读取问卷数据
file_path = "大学生就业胜任力问卷数据_偏低.xlsx"
df = pd.read_excel(file_path)

# 创建图像输出文件夹
output_folder = "question_charts"
os.makedirs(output_folder, exist_ok=True)

# 每一个问题生成一个柱状图
for column in df.columns:
    plt.figure(figsize=(6, 4))

    # 获取每个评分的频数（1~5）
    value_counts = df[column].value_counts().sort_index()

    # 绘制柱状图
    plt.bar(value_counts.index.astype(str), value_counts.values, color='skyblue', edgecolor='black')

    # 图表美化
    plt.title(f"{column} 回答分布")
    plt.xlabel("评分")
    plt.ylabel("人数")
    plt.xticks([1, 2, 3, 4, 5])
    plt.ylim(0, df.shape[0] + 5)  # 上限留白
    plt.grid(axis='y', linestyle='--', alpha=0.6)

    # 保存图像
    plt.rcParams["font.sans-serif"] = ["SimHei"]
    plt.rcParams["axes.unicode_minus"] = False
    plt.tight_layout()
    plt.savefig(f"{output_folder}/{column}_distribution.png")
    plt.close()

print(f"所有问题的柱状图已保存在文件夹 '{output_folder}' 中。")
