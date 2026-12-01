# -*- coding: utf-8 -*-
"""生成 pandas专项练习.ipynb（练习版，代码留 TODO）和 pandas专项练习_参考答案.ipynb。
用法：python tools/build_notebooks.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)}


def code(text):
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
            "source": text.splitlines(keepends=True)}


def new_nb(cells):
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.11"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


# ============================================================
# 任务定义：(模块标题, 任务卡markdown, 练习骨架代码, 参考答案代码)
# ============================================================
TASKS = [
    # ---------- 模块A ----------
    ("模块A：数据加载与检查",
     "## 任务1：加载数据集并查看基本信息\n"
     "**业务背景**（对应真题 2.1.1 第(1)问）：开发燃油效率预测模型前，先正确加载汽车数据集。\n\n"
     "**要求**：\n"
     "1. 加载 `data/auto-mpg.csv`，显示**前五行**数据\n"
     "2. 显示**每一列的数据类型**\n"
     "3. 显示数据的**行数和列数**（形状）\n\n"
     "**对应真题**：2.1.1（燃油效率）第(1)问；2.2.x 系列第(1)问几乎都考这个。\n",
     """import pandas as pd

# 1. 加载数据集 1分
data = pd.read_csv('data/auto-mpg.csv')

# 2. 显示前五行数据 1分
# TODO

# 3. 显示每一列的数据类型 1分
# TODO

# 4. 显示行数和列数
# TODO
""",
     """import pandas as pd

# 1. 加载数据集 1分
data = pd.read_csv('data/auto-mpg.csv')

# 2. 显示前五行数据 1分
print("数据集的前五行:")
print(data.head())

# 3. 显示每一列的数据类型 1分
print("\\n每一列的数据类型:")
print(data.dtypes)

# 4. 显示行数和列数
print("\\n数据形状(行,列):", data.shape)
"""),

    ("",
     "## 任务2：用 info / describe 全面体检\n"
     "**业务背景**（对应真题 2.2.x 第(1)问变体）：拿到会员运营数据，先全面检查结构和统计分布。\n\n"
     "**要求**：\n"
     "1. 加载 `data/members.csv`\n"
     "2. 用 `info()` 查看列类型和非空数量\n"
     "3. 用 `describe()` 查看数值列统计摘要\n"
     "4. 单独查看 `AnnualSpend`（年消费额）的最大值、平均值、中位数\n\n"
     "**提示**：`data['列名'].mean() / .median() / .max()`\n",
     """import pandas as pd

df = pd.read_csv('data/members.csv')

# 1. 查看整体信息（列类型、非空数量）
# TODO

# 2. 数值列统计摘要
# TODO

# 3. AnnualSpend 的平均值、中位数、最大值
# TODO
""",
     """import pandas as pd

df = pd.read_csv('data/members.csv')

# 1. 查看整体信息
df.info()

# 2. 数值列统计摘要
print(df.describe())

# 3. AnnualSpend 统计
print("平均年消费:", df['AnnualSpend'].mean())
print("中位数:", df['AnnualSpend'].median())
print("最大值:", df['AnnualSpend'].max())
"""),

    # ---------- 模块B ----------
    ("模块B：缺失值·重复值·类型清洗",
     "## 任务3：检查缺失值并删除缺失行\n"
     "**业务背景**（对应真题 2.1.1 第(2)问原句）：检查数据集中的缺失值并删除缺失值所在的行。\n\n"
     "**要求**：\n"
     "1. 加载 `data/orders.csv`\n"
     "2. 统计**每一列**的缺失值数量\n"
     "3. 删除含缺失值的行，并确认清洗后不再有缺失\n"
     "4. 打印清洗前后的行数对比\n\n"
     "**提示**：`isnull().sum()`、`dropna()`\n",
     """import pandas as pd

df = pd.read_csv('data/orders.csv')

# 1. 统计每列缺失值数量 2分
# TODO

# 2. 删除含缺失值的行 2分
df_clean = None  # TODO

# 3. 打印清洗前后行数，并确认无缺失
# TODO
""",
     """import pandas as pd

df = pd.read_csv('data/orders.csv')

# 1. 统计每列缺失值数量 2分
print("检查缺失值:")
print(df.isnull().sum())

# 2. 删除含缺失值的行 2分
df_clean = df.dropna()

# 3. 打印清洗前后行数，并确认无缺失
print(f"清洗前行数: {len(df)}, 清洗后行数: {len(df_clean)}")
print("\\n清洗后缺失值:")
print(df_clean.isnull().sum())
"""),

    ("",
     "## 任务4：脏字符串转数值（真题最爱考点之一）\n"
     "**业务背景**（对应真题 2.1.1 第(3)问）：订单表里部分金额被录成了 `¥199.00` 这样的字符串，无法直接计算。\n\n"
     "**要求**：\n"
     "1. 加载 `data/orders.csv`，先看 `Amount` 列的数据类型\n"
     "2. 把 `Amount` 列转换为数值类型——无法转换的值（如 `¥1305.32`）变为缺失值\n"
     "   （提示：先 `str.replace('¥','')`，再 `pd.to_numeric(errors='coerce')`）\n"
     "3. 删除 `Amount` 转换失败的行（`dropna(subset=['Amount'])`）\n"
     "4. 确认转换后 `Amount` 类型为 float64，打印总销售额\n\n"
     "**对应真题**：2.1.1 第(3)问 horsepower 列同款考法；电商类题常用 `¥`、`%`、`，` 千分位。\n",
     """import pandas as pd

df = pd.read_csv('data/orders.csv')

# 1. 查看 Amount 列类型（注意有的行是字符串）
print(df['Amount'].dtypes)

# 2. 去掉 ¥ 符号并转换为数值，无法转换的变 NaN 2分
df['Amount'] = None  # TODO

# 3. 删除 Amount 为缺失的行 1分
df = None  # TODO

# 4. 确认类型并打印总销售额
# TODO
""",
     """import pandas as pd

df = pd.read_csv('data/orders.csv')

# 1. 查看 Amount 列类型
print("转换前类型:", df['Amount'].dtypes)

# 2. 去掉 ¥ 符号并转换为数值 2分
df['Amount'] = df['Amount'].astype(str).str.replace('¥', '')
df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')

# 3. 删除转换失败（NaN）的行 1分
df = df.dropna(subset=['Amount'])

# 4. 确认类型并打印总销售额
print("转换后类型:", df['Amount'].dtypes)
print("总销售额:", df['Amount'].sum().round(2))
"""),

    ("",
     "## 任务5：重复值检测与去重\n"
     "**业务背景**（真题清洗规范必答点：去除重复数据）：订单表可能因重复提交出现完全相同的记录。\n\n"
     "**要求**：\n"
     "1. 统计 `data/orders.csv` 中**完全重复**的行数（`duplicated().sum()`）\n"
     "2. 删除完全重复的行，保留第一条\n"
     "3. 进阶：按 `OrderID` 去重（同一订单号只留一条），打印前后行数\n\n"
     "**提示**：`drop_duplicates()` 默认保留第一条；按列去重用 `drop_duplicates(subset=['OrderID'])`\n",
     """import pandas as pd

df = pd.read_csv('data/orders.csv')

# 1. 统计完全重复的行数 2分
# TODO

# 2. 删除完全重复行 2分
df_dedup = None  # TODO

# 3. 按 OrderID 去重并打印行数变化
# TODO
""",
     """import pandas as pd

df = pd.read_csv('data/orders.csv')

# 1. 统计完全重复的行数 2分
print("完全重复的行数:", df.duplicated().sum())

# 2. 删除完全重复行 2分
df_dedup = df.drop_duplicates()
print("去重后行数:", len(df_dedup))

# 3. 按 OrderID 去重
df_byid = df_dedup.drop_duplicates(subset=['OrderID'], keep='first')
print(f"按OrderID去重: {len(df_dedup)} -> {len(df_byid)}")
"""),

    ("",
     "## 任务6：异常值标记 + 前向/后向填充（真题 1.1.2 原题同款）\n"
     "**业务背景**（对应真题 1.1.2 第(3)问）：智慧农业传感器数据中，温度合理范围 -10~50℃、湿度 0~100%。"
     "要求标记异常值，并用前向/后向填充补上缺失，保存清洗结果。\n\n"
     "**要求**：\n"
     "1. 加载 `data/sensor_data.csv`\n"
     "2. 新增 `is_abnormal` 列：温度(<-10 或 >50) 或 湿度(<0 或 >100) 标记为 True，否则 False\n"
     "3. 打印异常值数量\n"
     "4. 对 `Value` 列缺失值先**前向填充**再**后向填充**\n"
     "5. 删除 `is_abnormal` 临时列，保存为 `cleaned_sensor_data.csv`（不要索引列）\n\n"
     "**提示**：`np.where(条件, True, False)`、`fillna(method='ffill')`（或新写法 `ffill()`）、`to_csv(..., index=False)`\n",
     """import pandas as pd
import numpy as np

data = pd.read_csv('data/sensor_data.csv')

# 1. 标记异常值：Temperature 超出 [-10,50]，Humidity 超出 [0,100] 3分
data['is_abnormal'] = None  # TODO

# 2. 打印异常值数量 2分
# TODO

# 3. Value 列前向填充 + 后向填充 4分
# TODO

# 4. 删除临时列并保存 cleaned_sensor_data.csv（不含索引） 4分
# TODO
""",
     """import pandas as pd
import numpy as np

data = pd.read_csv('data/sensor_data.csv')

# 1. 标记异常值 3分
data['is_abnormal'] = np.where(
    ((data['SensorType'] == 'Temperature') & ((data['Value'] < -10) | (data['Value'] > 50))) |
    ((data['SensorType'] == 'Humidity') & ((data['Value'] < 0) | (data['Value'] > 100))),
    True, False
)

# 2. 打印异常值数量 2分
print("异常值数量:", data['is_abnormal'].sum())

# 3. 前向/后向填充 4分
data['Value'] = data['Value'].ffill()
data['Value'] = data['Value'].bfill()

# 4. 保存清洗结果 4分
cleaned_data = data.drop(columns=['is_abnormal'])
cleaned_data.to_csv('cleaned_sensor_data.csv', index=False)
print("数据清洗完成，已保存为 'cleaned_sensor_data.csv'")
"""),

    # ---------- 模块C ----------
    ("模块C：统计分析（占比·分箱·分组）",
     "## 任务7：条件新列 + 数量占比统计（真题 1.1.1 第(1)问原题同款）\n"
     "**业务背景**：医院要统计住院天数超过 7 天的患者数量及其占比，超过 7 天定义为高风险患者。\n\n"
     "**要求**：\n"
     "1. 加载 `data/patient_data.csv`\n"
     "2. 用 `np.where` 新增 `RiskLevel` 列：住院天数 > 7 为「高风险患者」，否则「低风险患者」\n"
     "3. 用 `value_counts()` 统计两类患者数量\n"
     "4. 分别计算高风险、低风险患者的**占比**\n\n"
     "**提示**：占比 = 该类数量 / len(data)\n",
     """import pandas as pd
import numpy as np

data = pd.read_csv('data/patient_data.csv')

# 1. 新增 RiskLevel 列 3分
data['RiskLevel'] = None  # TODO

# 2. 统计两类患者数量 2分
risk_counts = None  # TODO

# 3. 计算高风险/低风险占比 各1分
# TODO

# 输出结果
# TODO
""",
     """import pandas as pd
import numpy as np

data = pd.read_csv('data/patient_data.csv')

# 1. 新增 RiskLevel 列 3分
data['RiskLevel'] = np.where(data['DaysInHospital'] > 7, '高风险患者', '低风险患者')

# 2. 统计两类患者数量 2分
risk_counts = data['RiskLevel'].value_counts()

# 3. 计算占比 各1分
high_risk_ratio = risk_counts['高风险患者'] / len(data)
low_risk_ratio = risk_counts['低风险患者'] / len(data)

print("高风险患者数量:", risk_counts['高风险患者'])
print("低风险患者数量:", risk_counts['低风险患者'])
print("高风险患者占比:", high_risk_ratio)
print("低风险患者占比:", low_risk_ratio)
"""),

    ("",
     "## 任务8：pd.cut 分箱 + 各区间高风险比例（真题 1.1.1 第(2)(3)问原题同款）\n"
     "**业务背景**：统计不同 BMI 区间中高风险患者的比例和患者数。区间：偏瘦(<18.5)、正常(18.5~23.9)、"
     "超重(24.0~27.9)、肥胖(28.0及以上)，使用**左闭右开**区间。\n\n"
     "**要求**：\n"
     "1. 用 `pd.cut` 按 bins `[0, 18.5, 24, 28, inf]`、标签 `['偏瘦','正常','超重','肥胖']` 新增 `BMIRange` 列\n"
     "2. 用 `groupby('BMIRange')` 统计每个区间中高风险患者的**比例**\n"
     "3. 用 `value_counts()` 统计每个区间的患者数\n"
     "4. 进阶：同样方法对年龄分箱（≤25、26-35、36-45、46-55、56-65、>65）统计高风险比例\n\n"
     "**提示**：比例用 `groupby('BMIRange')['RiskLevel'].apply(lambda x: (x == '高风险患者').mean())`\n",
     """import pandas as pd
import numpy as np

data = pd.read_csv('data/patient_data.csv')
data['RiskLevel'] = np.where(data['DaysInHospital'] > 7, '高风险患者', '低风险患者')

# 1. BMI 分箱（左闭右开 right=False） 4分
bmi_bins = [0, 18.5, 24, 28, np.inf]
bmi_labels = ['偏瘦', '正常', '超重', '肥胖']
data['BMIRange'] = None  # TODO

# 2. 每个BMI区间高风险比例 2分
bmi_risk_rate = None  # TODO

# 3. 每个BMI区间患者数 1分
bmi_patient_count = None  # TODO

# 4. 年龄分箱同款统计 4分
age_bins = [0, 26, 36, 46, 56, 66, np.inf]
age_labels = ['≤25岁', '26-35岁', '36-45岁', '46-55岁', '56-65岁', '＞65岁']
# TODO

# 输出结果
# TODO
""",
     """import pandas as pd
import numpy as np

data = pd.read_csv('data/patient_data.csv')
data['RiskLevel'] = np.where(data['DaysInHospital'] > 7, '高风险患者', '低风险患者')

# 1. BMI 分箱 4分（左闭右开）
bmi_bins = [0, 18.5, 24, 28, np.inf]
bmi_labels = ['偏瘦', '正常', '超重', '肥胖']
data['BMIRange'] = pd.cut(data['BMI'], bins=bmi_bins, labels=bmi_labels, right=False)

# 2. 每个BMI区间高风险比例 2分
bmi_risk_rate = data.groupby('BMIRange')['RiskLevel'].apply(lambda x: (x == '高风险患者').mean())

# 3. 每个BMI区间患者数 1分
bmi_patient_count = data['BMIRange'].value_counts()

# 4. 年龄分箱同款 4分
age_bins = [0, 26, 36, 46, 56, 66, np.inf]
age_labels = ['≤25岁', '26-35岁', '36-45岁', '46-55岁', '56-65岁', '＞65岁']
data['AgeRange'] = pd.cut(data['Age'], bins=age_bins, labels=age_labels, right=False)
age_risk_rate = data.groupby('AgeRange')['RiskLevel'].apply(lambda x: (x == '高风险患者').mean())
age_patient_count = data['AgeRange'].value_counts()

print("BMI区间中高风险患者的比例和患者数:")
print(bmi_risk_rate)
print(bmi_patient_count)
print("\\n年龄区间中高风险患者的比例和患者数:")
print(age_risk_rate)
print(age_patient_count)
"""),

    ("",
     "## 任务9：groupby 聚合统计（真题 1.1.2 第(1)(2)问原题同款）\n"
     "**业务背景**：智慧农业系统要统计每种传感器的数据数量和平均值，再按位置查看温湿度平均值的对比表。\n\n"
     "**要求**：\n"
     "1. 加载 `data/sensor_data.csv`\n"
     "2. 按传感器类型分组，计算每组数据**数量和平均值**（`agg(['count','mean'])`）\n"
     "3. 筛选出 Temperature 和 Humidity 两类数据，按「位置+类型」分组求平均，并用 `unstack()` 透视成对照表\n\n"
     "**提示**：筛选用 `data[data['SensorType'].isin(['Temperature','Humidity'])]`\n",
     """import pandas as pd

data = pd.read_csv('data/sensor_data.csv')

# 1. 每种传感器的数据数量和平均值 3分
sensor_stats = None  # TODO

# 2. 按位置统计温度和湿度平均值（透视表） 2分
location_stats = None  # TODO

# 输出结果
# TODO
""",
     """import pandas as pd

data = pd.read_csv('data/sensor_data.csv')

# 1. 每种传感器的数据数量和平均值 3分
sensor_stats = data.groupby('SensorType')['Value'].agg(['count', 'mean'])
print("传感器数据数量和平均值:")
print(sensor_stats)

# 2. 按位置统计温度和湿度平均值 2分
location_stats = data[data['SensorType'].isin(['Temperature', 'Humidity'])] \\
    .groupby(['Location', 'SensorType'])['Value'].mean().unstack()
print("\\n每个位置的温度和湿度平均值:")
print(location_stats)
"""),

    ("",
     "## 任务10：分箱流失分析 + 排序 TOP N\n"
     "**业务背景**（对应真题 3.1.1 分析报告的数据支撑）：会员运营要找出流失风险最高的年龄段和消费 TOP 会员。\n\n"
     "**要求**：\n"
     "1. 加载 `data/members.csv`，把 Age 分为 5 组：18-25、26-35、36-45、46-55、56+（`pd.cut`，右闭合即可）\n"
     "2. 统计每个年龄段的**流失率**（Churned 均值）和人数，按流失率从高到低排序\n"
     "3. 找出年消费额最高的 **10 位会员**（`nlargest`）\n"
     "4. 用 `crosstab` 统计会员等级 × 是否流失的交叉表\n\n"
     "**提示**：`sort_values(ascending=False)`、`nlargest(10, 'AnnualSpend')`、`pd.crosstab(df['A'], df['B'])`\n",
     """import pandas as pd

df = pd.read_csv('data/members.csv')

# 1. 年龄分箱 3分
bins = [17, 25, 35, 45, 55, 200]
labels = ['18-25', '26-35', '36-45', '46-55', '56+']
df['AgeGroup'] = None  # TODO

# 2. 各年龄段流失率+人数，按流失率降序 3分
churn_stats = None  # TODO

# 3. 年消费 TOP10 会员 2分
top10 = None  # TODO

# 4. 会员等级×是否流失交叉表 2分
ct = None  # TODO

# 输出结果
# TODO
""",
     """import pandas as pd

df = pd.read_csv('data/members.csv')

# 1. 年龄分箱 3分
bins = [17, 25, 35, 45, 55, 200]
labels = ['18-25', '26-35', '36-45', '46-55', '56+']
df['AgeGroup'] = pd.cut(df['Age'], bins=bins, labels=labels)

# 2. 各年龄段流失率+人数 3分
churn_stats = df.groupby('AgeGroup').agg(
    churn_rate=('Churned', 'mean'),
    count=('Churned', 'count'),
).sort_values('churn_rate', ascending=False)
print("各年龄段流失率(降序):")
print(churn_stats)

# 3. TOP10 2分
top10 = df.nlargest(10, 'AnnualSpend')[['MemberID', 'AgeGroup', 'AnnualSpend']]
print("\\n年消费TOP10:")
print(top10)

# 4. 交叉表 2分
ct = pd.crosstab(df['MemberLevel'], df['Churned'])
print("\\n会员等级×是否流失:")
print(ct)
"""),

    # ---------- 模块D ----------
    ("模块D：建模前处理（编码·标准化·划分）",
     "## 任务11：缺失填充 + 类别编码 + 标准化\n"
     "**业务背景**（对应真题 2.1.x / 2.2.x 通用流程）：建模前要把缺失值补上、类别变量编码、数值变量标准化。\n\n"
     "**要求**：\n"
     "1. 加载 `data/members.csv`，用**均值**填充 Age 缺失（保留整数或浮点均可）\n"
     "2. 用 `LabelEncoder` 把 `MemberLevel` 编码为数字\n"
     "3. 用 `pd.get_dummies` 把 `MemberLevel` 做独热编码（另一种考法）\n"
     "4. 对 `Age`、`AnnualSpend`、`VisitFrequency` 做 **StandardScaler** 标准化\n"
     "5. 再用 **MinMaxScaler** 把 AnnualSpend 缩放到 [0,1]（两种缩放都要会）\n\n"
     "**提示**：scaler 用法都是 `scaler.fit_transform(df[cols])`\n",
     """import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler, MinMaxScaler

df = pd.read_csv('data/members.csv')

# 1. Age 均值填充 2分
# TODO

# 2. LabelEncoder 编码 MemberLevel 2分
le = LabelEncoder()
# TODO

# 3. get_dummies 独热编码 2分
# TODO

# 4. StandardScaler 标准化三个数值列 2分
num_cols = ['Age', 'AnnualSpend', 'VisitFrequency']
# TODO

# 5. MinMaxScaler 缩放 AnnualSpend 2分
# TODO
""",
     """import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler, MinMaxScaler

df = pd.read_csv('data/members.csv')

# 1. Age 均值填充 2分
df['Age'] = df['Age'].fillna(df['Age'].mean())
print("Age缺失数(填充后):", df['Age'].isnull().sum())

# 2. LabelEncoder 2分
le = LabelEncoder()
df['MemberLevel_encoded'] = le.fit_transform(df['MemberLevel'])
print("\\nLabelEncoder 结果:", dict(zip(le.classes_, le.transform(le.classes_))))

# 3. get_dummies 2分
df_ohe = pd.get_dummies(df, columns=['MemberLevel'])
print("\\n独热编码后的列:")
print([c for c in df_ohe.columns if 'MemberLevel_' in c])

# 4. StandardScaler 2分
num_cols = ['Age', 'AnnualSpend', 'VisitFrequency']
scaler = StandardScaler()
df[num_cols] = scaler.fit_transform(df[num_cols])
print("\\n标准化后均值(≈0):", df[num_cols].mean().round(3).tolist())

# 5. MinMaxScaler 2分
mm = MinMaxScaler()
df['Spend_scaled'] = mm.fit_transform(df[['AnnualSpend']])
print("缩放范围:", df['Spend_scaled'].min(), "~", df['Spend_scaled'].max())
"""),

    ("",
     "## 任务12：完整建模前处理流水线（真题 2.1.1 第(4)-(8)问全流程）\n"
     "**业务背景**（对应真题 2.1.1 完整流程）：对汽车数据做标准化 → 选特征 → 设目标变量 → 划分训练/测试集 → 保存清洗数据。\n\n"
     "**要求**：\n"
     "1. 加载 `data/auto-mpg.csv`，删除缺失行，horsepower 列 `pd.to_numeric(errors='coerce')` 后再删缺失\n"
     "2. 对数值列 `['displacement','horsepower','weight','acceleration']` 做 StandardScaler\n"
     "3. 特征选择：`cylinders, displacement, horsepower, weight, acceleration, model year, origin`；目标变量 `mpg`\n"
     "4. `train_test_split` 按 **8:2** 划分，`random_state=42`\n"
     "5. 把特征+目标合并保存为 `cleaned_auto_data.csv`（不含索引）\n\n"
     "**提示**：`X = data[selected_features]`，`y = data['mpg']`；合并 `cleaned = X.copy(); cleaned['mpg'] = y`\n",
     """import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

# 1. 加载并清洗（缺失行、horsepower转数值） 2分
# TODO

# 2. 标准化数值列 1分
numerical_features = ['displacement', 'horsepower', 'weight', 'acceleration']
# TODO

# 3. 特征选择与目标变量 2分
selected_features = ['cylinders', 'displacement', 'horsepower', 'weight', 'acceleration', 'model year', 'origin']
X = None  # TODO
y = None  # TODO

# 4. 8:2 划分训练集测试集 1分
# TODO

# 5. 合并保存 cleaned_auto_data.csv 2分
# TODO
""",
     """import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

# 1. 加载并清洗 2分
data = pd.read_csv('data/auto-mpg.csv')
print("检查缺失值:")
print(data.isnull().sum())
data = data.dropna()
data['horsepower'] = pd.to_numeric(data['horsepower'], errors='coerce')
data = data.dropna(subset=['horsepower'])

# 2. 标准化数值列 1分
numerical_features = ['displacement', 'horsepower', 'weight', 'acceleration']
scaler = StandardScaler()
data[numerical_features] = scaler.fit_transform(data[numerical_features])

# 3. 特征选择与目标变量 2分
selected_features = ['cylinders', 'displacement', 'horsepower', 'weight', 'acceleration', 'model year', 'origin']
X = data[selected_features]
y = data['mpg']

# 4. 8:2 划分 1分
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"训练集: {X_train.shape}, 测试集: {X_test.shape}")

# 5. 合并保存 2分
cleaned_data = X.copy()
cleaned_data['mpg'] = y
cleaned_data.to_csv('cleaned_auto_data.csv', index=False)
print("\\n清洗后的数据已保存到 cleaned_auto_data.csv")
"""),
]

# ============================================================
# 组装练习版 / 答案版 notebook
# ============================================================
practice_cells, answer_cells = [], []

intro = (
    "# Pandas 专项练习（人工智能训练师三级·实操）\n\n"
    "**依据**：真题库 40 道操作题答案中，15 道题（1.1.x 全部、2.1.x 全部、2.2.x 全部）使用 pandas。\n\n"
    "**使用方法**：\n"
    "1. 在本目录启动 Jupyter（`jupyter notebook`），打开本文件逐题完成\n"
    "2. 每题先自己写，再对照 `pandas专项练习_参考答案.ipynb`\n"
    "3. 各题标注了对应的真题编号——练完可到 "
    "`../theory/人工智能训练师三级素材/操作题答案` 看原题全文\n"
    "4. 数据文件在 `data/` 目录；练习中生成的结果 CSV 会输出到本目录\n\n"
    "**考点覆盖**（按真题出现频次排序）：astype/dtype 类型处理、value_counts、groupby+agg、"
    "train_test_split、read_csv/head、StandardScaler、LabelEncoder、pd.cut 分箱、"
    "fillna/dropna 缺失处理、pd.to_numeric、duplicated/drop_duplicates、"
    "to_csv 保存、sort_values/nlargest、crosstab。\n"
)
practice_cells.append(md(intro))
answer_cells.append(md(intro.replace("打开本文件逐题完成，再对照参考答案。",
                                     "本文件为参考答案，建议先在练习版写完再看。")))

for module, task_md, skeleton, solution in TASKS:
    if module:
        practice_cells.append(md(f"---\n# {module}\n"))
        answer_cells.append(md(f"---\n# {module}\n"))
    practice_cells.append(md(task_md))
    practice_cells.append(code(skeleton))
    answer_cells.append(md(task_md))
    answer_cells.append(code(solution))


def write_nb(nb, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)
    print("written:", path)


write_nb(new_nb(practice_cells), os.path.join(OUT, "pandas专项练习.ipynb"))
write_nb(new_nb(answer_cells), os.path.join(OUT, "pandas专项练习_参考答案.ipynb"))
