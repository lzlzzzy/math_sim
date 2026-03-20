# -*- coding: UTF-8 -*-
import numpy as np
import pandas as pd
from scipy.optimize import minimize

# 伪造数据（新能源汽车市场）
np.random.seed(42)  # 设定随机种子，保证结果可复现
num_cars = 10  # 10 款不同车型

data = {
    "车型": [f"车{chr(65 + i)}" for i in range(num_cars)],
    "价格": np.random.uniform(10, 40, num_cars),  # 价格（单位：万元）
    "市场份额": np.random.uniform(0.01, 0.2, num_cars)  # 市场份额（总和需小于1）
}

# 归一化市场份额，确保总和小于 1
data["市场份额"] = data["市场份额"] / data["市场份额"].sum() * 0.9

# 生成产品特征（续航里程、充电时间、动力性能、品牌知名度）
data["续航里程"] = np.random.uniform(300, 700, num_cars)  # 续航 300-700km
data["充电时间"] = np.random.uniform(0.5, 1.5, num_cars)  # 充电时间 0.5-1.5 小时
data["动力性能"] = np.random.uniform(100, 400, num_cars)  # 动力 100-400马力
data["品牌知名度"] = np.random.uniform(50, 100, num_cars)  # 知名度 50-100

# 转换为 DataFrame
df = pd.DataFrame(data)


# BLP 模型的执行函数
def execute(dataframe1=None, dataframe2=None, dataframe3=None):
    if dataframe1 is None or dataframe1.empty:
        raise ValueError("错误: dataframe1 为空，请提供有效数据！")

    # 读取数据
    price = dataframe1["价格"].values  # 价格变量
    market_share = dataframe1["市场份额"].values  # 市场份额
    X = dataframe1[["续航里程", "充电时间", "动力性能", "品牌知名度"]].values  # 产品特征

    # 计算外部市场份额
    market_share_0 = 1 - market_share.sum()

    # 计算 Log 市场份额比
    log_market_share_ratio = np.log(market_share) - np.log(market_share_0)

    # 目标函数 (最小化误差)
    def blp_loss(params):
        alpha, beta = params[0], params[1:]  # 价格系数 alpha, 其他特征系数 beta
        mean_utility = X @ beta - alpha * price  # 均值效用 δ
        predicted_market_share_ratio = mean_utility
        return np.sum((predicted_market_share_ratio - log_market_share_ratio) ** 2)

    # 估计参数
    initial_params = np.zeros(X.shape[1] + 1)
    result = minimize(blp_loss, initial_params, method="L-BFGS-B")
    alpha_opt, beta_opt = result.x[0], result.x[1:]

    # 计算价格弹性
    price_elasticity = -alpha_opt * price * (1 - market_share)

    # 结果 DataFrame
    result_df = pd.DataFrame({
        "车型": dataframe1["车型"],
        "价格": price,
        "市场份额": market_share,
        "价格弹性": price_elasticity
    })

    return result_df


# 运行 BLP 模型
result = execute(df)
print(result)
