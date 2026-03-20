import pandas as pd
import numpy as np

# 设置随机种子以便复现
np.random.seed(42)

# 问卷题项数量
num_questions = 20  # 从第7题到第26题，共20道题
num_responses = 183  # 样本数量

# 问题编号列表
question_labels = [f"Q{i}" for i in range(7, 27)]

# 评分范围
scale = [1, 2, 3, 4, 5]

# 设置一个权重偏低的分布策略，偏向1-3分
# 比如：[1分:30%, 2分:35%, 3分:20%, 4分:10%, 5分:5%]
probabilities = [0.30, 0.35, 0.20, 0.10, 0.05]

# 生成数据
data = []
for _ in range(num_responses):
    row = np.random.choice(scale, size=num_questions, p=probabilities)

    # 为避免所有问卷都太相似，加入轻微随机扰动
    noise_index = np.random.randint(0, num_questions)
    row[noise_index] = np.random.choice(scale)

    data.append(row)

# 转为 DataFrame
df = pd.DataFrame(data, columns=question_labels)

# 保存为 Excel
df.to_excel("大学生就业胜任力问卷数据_偏低.xlsx", index=False)

print("问卷数据已保存为 Excel 文件。")
