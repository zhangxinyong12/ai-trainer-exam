# Pandas 专项练习

针对「人工智能训练师三级·实操」的 pandas 集中训练。

## 为什么练这个

真题库 40 道操作题答案中，**15 道题用 pandas**（`1.1.x` 全部 5 题、`2.1.x` 全部 5 题、`2.2.x` 全部 5 题）——实操的代码题几乎全部围绕 pandas 数据处理展开。

完整真题素材都在本仓库：

| 位置 | 内容 |
|---|---|
| `../theory/人工智能训练师三级素材/操作题答案/` | 40 道题的完整答案（含逐题分值） |
| `../theory/人工智能训练师三级素材/人工智能训练师三级上网素材/` | 每题的 ipynb 骨架 + 真实数据集（约 250MB） |
| [reni8911/2025-AI-Trainer-practices-FORKED](https://github.com/reni8911/2025-AI-Trainer-practices-FORKED) | 6 道题的可运行版（含 example.ipynb），fork 自 qgao233 |

## 本目录内容

```
pandas专项/
├── README.md                    ← 本文件
├── 考点速查表.md                ← 考前速览：句式→代码对照
├── pandas专项练习.ipynb         ← 12 个任务，代码留 TODO
├── pandas专项练习_参考答案.ipynb ← 完整答案（已验证可跑通）
├── data/                        ← 练习数据
│   ├── auto-mpg.csv             ← 真题数据（2.1.1 汽车）
│   ├── sensor_data.csv          ← 真题数据（1.1.2 传感器，1万行）
│   ├── patient_data.csv         ← 真题数据（1.1.1 患者）
│   ├── orders.csv               ← 自制（脏金额¥/重复行/缺失）
│   └── members.csv              ← 自制（会员流失分析）
└── tools/                       ← 数据生成与 notebook 构建脚本
```

## 12 个任务与真题对照

| # | 任务 | 真题原型 |
|---|---|---|
| 1 | 加载数据集 + head/dtypes/shape | 2.1.1(1) |
| 2 | info/describe 全面体检 | 2.2.x 通用 |
| 3 | 检查缺失值并删除缺失行 | 2.1.1(2) |
| 4 | 脏字符串（¥）转数值 + dropna(subset=) | 2.1.1(3) horsepower 同款 |
| 5 | 重复值检测与去重 | 清洗规范考点 |
| 6 | 异常值标记 + ffill/bfill + 保存 cleaned csv | 1.1.2(3) 原题 |
| 7 | np.where 条件列 + value_counts + 占比 | 1.1.1(1) 原题 |
| 8 | pd.cut 分箱 + groupby 各区间比例 | 1.1.1(2)(3) 原题 |
| 9 | groupby+agg + isin 筛选 + unstack 透视 | 1.1.2(1)(2) 原题 |
| 10 | 分箱流失率 + nlargest + crosstab | 3.1.1 分析类 |
| 11 | fillna + LabelEncoder/get_dummies + StandardScaler/MinMaxScaler | 2.1.x/2.2.x 通用 |
| 12 | 完整流水线：清洗→标准化→选特征→8:2划分→保存 | 2.1.1(4)-(8) 全流程 |

## 使用方法

```bash
cd pandas专项
jupyter notebook        # 打开 pandas专项练习.ipynb
```

1. 逐题写代码，对照参考答案 notebook 批改
2. 每题标注了真题编号，可去 `操作题答案/` 看原题全文和评分表
3. 做完专项后，**直接刷真题素材**：打开 `上网素材/1.1.2/1.1.2.ipynb` 等骨架文件，按 `操作题答案/1.1.2_答案.md` 补全，这是最接近考场的方式

## 建议刷题顺序

1. 本专项 12 题（约 3-4 小时，把套路记熟）
2. `考点速查表.md` 过一遍（考前 30 分钟）
3. 真题 15 道 pandas 题按 1.1.x → 2.1.x → 2.2.x 顺序各做一遍（每题 20-30 分钟）
4. 考前再看「考试答题要点」（速查表第五节：文件命名、html 导出、规范文档句式）
