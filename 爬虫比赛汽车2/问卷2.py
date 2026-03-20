import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter

# 加载数据
df = pd.read_csv('新能源汽车问卷模拟数据.csv')

# 设置中文字体（适用于支持的系统）
plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False

# 1. 性别分布
plt.figure(figsize=(5, 4))
sns.countplot(x='1.性别', data=df)
plt.title('性别分布')
plt.tight_layout()
plt.show()

# 2. 年龄分布
plt.figure(figsize=(6, 4))
sns.histplot(df['2.年龄'], bins=15, kde=True)
plt.title('年龄分布')
plt.xlabel('年龄')
plt.tight_layout()
plt.show()

# 3. 教育程度分布
plt.figure(figsize=(6, 4))
sns.countplot(x='3.受教育程度', data=df, order=df['3.受教育程度'].value_counts().index)
plt.title('教育程度分布')
plt.tight_layout()
plt.show()

# 4. 月收入分布
plt.figure(figsize=(6, 4))
sns.countplot(x='4.月收入', data=df, order=df['4.月收入'].value_counts().index)
plt.title('月收入分布')
plt.tight_layout()
plt.show()

# 5. 出行方式词云
transport_all = ','.join(df['5.出行方式'].dropna().tolist()).split(',')
transport_counts = Counter(transport_all)
wc = WordCloud(font_path='simhei.ttf', background_color='white', width=800, height=400)
plt.figure(figsize=(10, 5))
plt.imshow(wc.generate_from_frequencies(transport_counts), interpolation='bilinear')
plt.axis('off')
plt.title("出行方式词云")
plt.show()

# 6. 职业分布
plt.figure(figsize=(6, 4))
sns.countplot(x='职业', data=df, order=df['职业'].value_counts().index)
plt.title('职业分布')
plt.tight_layout()
plt.show()

# 7. Likert题项分布（Q6 - Q24）
likert_cols = [col for col in df.columns if col.startswith('6.') or col.startswith('7.') or col.startswith('8.') or col.startswith('9.') or col.startswith('1')]
for col in df.columns[6:25]:
    plt.figure(figsize=(6, 3))
    sns.countplot(x=col, data=df, order=['完全不同意', '不太同意', '一般', '比较同意', '完全同意'])
    plt.title(f'{col}')
    plt.tight_layout()
    plt.show()

# 8. 购车接受价格 词云
price_all = ','.join(df['25.购车接受价格'].dropna().tolist()).split(',')
price_counts = Counter(price_all)
plt.figure(figsize=(10, 5))
plt.imshow(WordCloud(font_path='simhei.ttf', background_color='white').generate_from_frequencies(price_counts), interpolation='bilinear')
plt.axis('off')
plt.title("购车接受价格词云")
plt.show()

# 9. 意向品牌 词云
brand_all = ','.join(df['26.意向品牌'].dropna().tolist()).split(',')
brand_counts = Counter(brand_all)
plt.figure(figsize=(10, 5))
plt.imshow(WordCloud(font_path='simhei.ttf', background_color='white').generate_from_frequencies(brand_counts), interpolation='bilinear')
plt.axis('off')
plt.title("意向品牌词云")
plt.show()
