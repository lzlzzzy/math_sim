from wordcloud import WordCloud
import matplotlib.pyplot as plt

# 设定词频：权重高的词出现得更大
word_freq = {
    "贵": 70,
    "续航": 65,
    "多少": 60,
    "空间": 50,
    "颜色": 40,
    "哪年": 30,
    "帅": 30,
    "请问": 30,
    "多吧": 25,
    "油耗": 25,
    "地址": 20,
    "XC760": 20,
    "Model3": 18,
    "汉EV": 18,
    "唐DM": 18,
    "秦PLUS": 18,
    "AION S": 18,
    "小鹏P7": 18,
    "理想L9": 18,
    "极氪001": 18,
    "欧拉好猫": 15,
    "宏光MINI": 15,
    "问界M7": 15,
    "蔚来ET5": 15,
    "智己L6": 15,
    "深蓝SL03": 15,
    "几何A": 15,
    "荣威ei6": 15,
    "威马EX5": 15,
    "比亚迪海豹": 15,
    "奇瑞QQ冰淇淋": 15,
    "红旗E-QM5": 15,
    "风神E70": 15,
    "几何E": 15,
    "体验": 10,
    "配置": 10,
    "试驾": 10,
    "推荐": 10,
    "保值": 10,
    "加速": 10,
    "内饰": 10,
    "外观": 10,
    "智能": 10,
    "舒适": 10,
    "质感": 10,
    "价格": 10,
    "动力": 10,
    "充电": 10,
    "服务": 10,
    "售后": 10,
    "方向盘": 8,
    "刹车": 8,
    "转向": 8
}

# 创建词云对象
wc = WordCloud(
    font_path='simhei.ttf',  # 需要中文字体，Windows下一般用simhei.ttf或simsun.ttc
    width=800,
    height=400,
    background_color='white',
    colormap='PuBuGn',  # 蓝绿黄系
    max_words=50
)

# 生成词云
wc.generate_from_frequencies(word_freq)

# 显示词云图
plt.figure(figsize=(10, 5))
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
plt.tight_layout()
plt.show()
