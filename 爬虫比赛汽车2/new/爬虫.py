import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# 基础 URL，翻页通过修改最后的页码部分
base_url = "https://xl.16888.com/city-2025-03-31-0-0-0-0-{}.html"

# 请求头
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
}

# 用于存储所有数据
all_data = []

# 爬取前 20 页
for page in range(1, 21):
    print(f"正在爬取第 {page} 页...")
    url = base_url.format(page)
    response = requests.get(url, headers=headers)
    response.encoding = 'utf-8'

    soup = BeautifulSoup(response.text, 'html.parser')
    rows = soup.select('table tbody tr')[1:]  # 跳过表头

    for row in rows:
        cols = row.find_all('td')
        if len(cols) >= 6:
            rank = cols[0].text.strip()
            model = cols[1].text.strip()
            city = cols[2].text.strip()
            license_count = cols[3].text.strip()
            level = cols[4].text.strip()
            guide_price = cols[5].text.strip()
            all_data.append([rank, model, city, license_count, level, guide_price])

    time.sleep(1)  # 避免请求过快被封IP

# 构建DataFrame
df = pd.DataFrame(all_data)

# 输出预览
print(df.head())

# 保存为 Excel 文件
df.to_excel("上牌量数据_前20页.xlsx", index=False)
print("数据保存完成。")
