import requests
from bs4 import BeautifulSoup

# 目标网页 URL
url = 'https://price.pcauto.com.cn/price/q-rl41_42_43_9998.html'

# 发送 GET 请求
response = requests.get(url)

# 设置编码格式
response.encoding = response.apparent_encoding

# 解析网页内容
soup = BeautifulSoup(response.text, 'html.parser')

# 找到包含车信息的所有 <a> 元素
car_elements = soup.find_all('a', class_='flex w-full flex-col items-center')

# 用于存储提取到的车辆信息
car_info = []

# 遍历每一个车的元素，提取车名和价格范围
for car in car_elements:
    # 获取车辆名称
    car_name = car.find('div',
                        class_='relative -mt-2 max-w-full overflow-hidden text-ellipsis whitespace-nowrap text-base text-[#333] hover:text-orange').text.strip()

    # 获取价格范围
    price_range = car.find('div',
                           class_='mt-1 mb-[6px] max-w-full overflow-hidden text-ellipsis whitespace-nowrap text-base font-semibold text-orange').text.strip()

    # 将车名和价格范围保存到列表
    car_info.append({
        'name': car_name,
        'price': price_range
    })

# 打印所有抓取到的车辆信息
for car in car_info:
    print(f"车名: {car['name']}, 价格范围: {car['price']}")
