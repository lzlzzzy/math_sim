import pandas as pd


def aggregate_city_registrations(input_file, output_file):
    # 读取 Excel 文件
    df = pd.read_excel(input_file)

    # 确保上牌量列是数值型
    df['上牌量'] = pd.to_numeric(df['上牌量'], errors='coerce')

    # 按城市汇总上牌量
    city_summary = df.groupby("城市", as_index=False)['上牌量'].sum()

    # 按上牌量降序排序
    city_summary = city_summary.sort_values(by='上牌量', ascending=False)

    # 保存结果到新的 Excel 文件
    city_summary.to_excel(output_file, index=False)
    print(f"数据已处理并保存至 {output_file}")


# 使用示例
input_file = "car_data_full.xlsx"  # 输入文件路径
output_file = "city_registration_summary.xlsx"  # 输出文件路径
aggregate_city_registrations(input_file, output_file)
