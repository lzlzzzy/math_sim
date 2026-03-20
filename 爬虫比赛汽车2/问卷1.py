import random
import pandas as pd

# 定义选项
gender = ['男', '女']
education = ['专科以下', '专科', '本科', '硕士及以上']
income = ['4000以下', '4001-6000', '6001-10000', '10001-20000', '20001以上']
transport = ['步行', '自行车', '自驾车', '出租车', '公共交通']
jobs = ['学生', '企业员工', '教师', '公务员', '自由职业者', '其他']
likert = ['完全不同意', '不太同意', '一般', '比较同意', '完全同意']
price_range = ['10万以下', '11-20万', '21-30万', '31-50万', '50-100万', '100万以上']
brands = ['比亚迪', '小米', '特斯拉', '蔚来', '吉利', '其他']

# 模拟多选题（最多3个选项）
def random_multichoice(options, min_c=1, max_c=3):
    return random.sample(options, random.randint(min_c, max_c))

# 模拟五点量表（偏向“比较同意”和“完全同意”）
def biased_likert():
    return random.choices(
        likert,
        weights=[0.05, 0.1, 0.2, 0.4, 0.25],
        k=1
    )[0]

# 模拟具体年龄（18-79岁），权重偏向年轻群体
def random_age():
    return random.choices(
        population=range(18, 80),
        weights=[0.15]*13 + [0.2]*10 + [0.15]*10 + [0.05]*29,
        k=1
    )[0]

# 开始生成数据
data = []
for _ in range(300):
    row = {
        '1.性别': random.choice(gender),
        '2.年龄': random_age(),
        '3.受教育程度': random.choices(education, weights=[0.1, 0.25, 0.5, 0.15])[0],
        '4.月收入': random.choices(income, weights=[0.2, 0.3, 0.3, 0.15, 0.05])[0],
        '5.出行方式': ','.join(random_multichoice(transport, 1, 2)),
        '职业': random.choice(jobs),
    }

    # Q6-Q24 为 Likert 五点量表
    for i in range(6, 25):
        row[f'{i}.Q{i}'] = biased_likert()

    row['25.购车接受价格'] = ','.join(random_multichoice(price_range, 1, 3))
    row['26.意向品牌'] = ','.join(random_multichoice(brands, 1, 3))
    data.append(row)

# 保存为CSV
df = pd.DataFrame(data)
df.to_csv('新能源汽车问卷模拟数据.csv', index=False, encoding='utf-8-sig')
print("✅ 已生成300条模拟数据，保存在 '新能源汽车问卷模拟数据2.csv'")
