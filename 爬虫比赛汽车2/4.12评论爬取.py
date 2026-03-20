import requests
from bs4 import BeautifulSoup
import pandas as pd

# 存储所有数据的列表
data = []

# 爬取多个页面
for i in range(1, 18):  # 从1到18，遍历每个页面
    # 生成每个页面的URL
    url = f'https://www.dongchedi.com/auto/series/score/4899-x-S0-x-x-x-{i}'

    # 发送HTTP请求
    response = requests.get(url)

    # 如果请求成功，解析页面
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')

        # 找到所有评分条目（例如车主评分信息）
        reviews = soup.find_all('article', {
            'class': 'tw-grid tw-grid-cols-40 tw-mt-12 tw-text-12 tw-leading-5 tw-bg-white tw-py-16 tw-px-12'})

        # 遍历每条评论信息
        for review in reviews:
            try:
                # 车主姓名
                author_name = review.find('a', {'class': 'line-1 tw-text-14 tw-font-bold tw-mr-4'}).text.strip()

                # 评分信息
                score_section = review.find('div', {'class': 'tw-flex xl:tw-block'})
                scores = [score.text.strip() for score in
                          score_section.find_all('p', {'class': 'styles_score-item__2KcxU'})]

                # 车型信息
                car_model = review.find('span', {'class': 'tw-ml-4 tw-font-bold tw-text-16'}).text.strip()

                # 购车点评内容
                review_content = review.find('p', {
                    'class': 'line-4 tw-text-16 tw-leading-26 tw-cursor-pointer'}).text.strip()

                # 获取裸车价、购买地点、续航
                car_price = None
                car_range = None
                purchase_location = None

                # 获取购买地点，裸车价格，续航信息
                details_section = review.find('div', {'class': 'tw-flex xl:tw-block'})
                if details_section:
                    details = details_section.find_all('div', {
                        'class': 'tw-flex-1 tw-table-cell tw-align-middle tw-text-center'})
                    if len(details) > 2:
                        car_price = details[2].find('p', class_='tw-font-semibold xl:tw-font-normal').text.strip()
                    if len(details) > 3:
                        car_range = details[3].find('p', class_='tw-font-semibold xl:tw-font-normal').text.strip()
                    if len(details) > 1:
                        purchase_location = details[1].find('p',
                                                            class_='tw-font-semibold xl:tw-font-normal').text.strip()

                # 存储一条记录
                data.append({
                    '车主姓名': author_name,
                    '车型': car_model,
                    '评分_综合': scores[0] if len(scores) > 0 else None,
                    '评分_外观': scores[1] if len(scores) > 1 else None,
                    '评分_内饰': scores[2] if len(scores) > 2 else None,
                    '评分_配置': scores[3] if len(scores) > 3 else None,
                    '评分_空间': scores[4] if len(scores) > 4 else None,
                    '评分_续航能耗': scores[5] if len(scores) > 5 else None,
                    '评分_驾驶感受': scores[6] if len(scores) > 6 else None,
                    '购车点评': review_content,
                    '裸车价': car_price,
                    '续航': car_range,
                    '购买地点': purchase_location
                })
            except Exception as e:
                print(f"获取一条评论时出错: {e}")
                continue

    else:
        print(f"请求失败：{url} 返回状态码：{response.status_code}")

# 将数据保存为 DataFrame
df = pd.DataFrame(data)

# 将 DataFrame 保存为 Excel 文件
df.to_excel('car_model_reviews_all_pages.xlsx', index=False, engine='openpyxl')

print("爬取的数据已成功保存到 Excel 文件！")
