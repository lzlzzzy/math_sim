import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
base_url = "https://xl.16888.com/city-2025-01-0-0-0-0-0-{}.html"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
response = requests.get(base_url.format(1), headers=headers)
response.encoding = response.apparent_encoding  # 自动检测编码
if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    last_page = int(soup.find_all("a", class_="lineBlock num")[-1].text.strip())
    print(f"总页数: {last_page}")
    car_data = []
    for page in range(1, last_page + 1):
        print(f"正在爬取第 {page} 页...")
        url = base_url.format(page)
        response = requests.get(url, headers=headers)
        response.encoding = response.apparent_encoding
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            table_body = soup.find("tbody")
            for row in table_body.find_all("tr"):
                columns = row.find_all("td")
                if len(columns) >= 6:
                    rank = columns[0].text.strip()  # 排名
                    model = columns[1].find("a").text.strip() if columns[1].find("a") else None  # 车型
                    city = columns[2].find("a").text.strip() if columns[2].find("a") else None  # 城市
                    registration_count = columns[3].find("em").text.strip() if columns[3].find("em") else None  # 上牌量
                    category = columns[4].find("a").text.strip() if columns[4].find("a") else None  # 级别
                    price = columns[5].find("span").text.strip() if columns[5].find("span") else None  # 指导价
                    car_data.append([rank, model, city, registration_count, category, price])
        else:
            print(f"⚠️ 第 {page} 页请求失败，状态码：{response.status_code}")
        time.sleep(2)
    df = pd.DataFrame(car_data, columns=["排名", "车型", "城市", "上牌量", "级别", "指导价(万元)"])
    df.to_excel("car_data_full.xlsx", index=False, engine="openpyxl")
    print("✅ 所有页面数据已成功爬取并保存到 'car_data_full.xlsx'")
else:
    print(f"❌ 首页请求失败，状态码：{response.status_code}")
