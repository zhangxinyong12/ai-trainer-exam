# -*- coding: utf-8 -*-
"""生成 pandas 专项练习用的补充数据集（orders.csv / members.csv）。
真题数据 sensor_data.csv / auto-mpg.csv / patient_data.csv 已从素材包复制到 data/，
本脚本只生成真题素材里没有覆盖的题型数据：脏字符串金额、重复行、类别分箱等。
用法：python tools/generate_data.py
"""
import numpy as np
import pandas as pd
import os

rng = np.random.default_rng(42)
out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
os.makedirs(out_dir, exist_ok=True)

# ---------- orders.csv：电商订单，含 NaN、重复行、脏字符串金额 ----------
n = 300
cities = ["北京", "上海", "广州", "深圳", "杭州", "成都"]
pays = ["支付宝", "微信支付", "银行卡", "货到付款"]
rows = []
for i in range(1, n + 1):
    amount = float(np.round(rng.uniform(20, 2000), 2))
    qty = int(rng.integers(1, 6))
    days = int(rng.integers(1, 10))
    row = {
        "OrderID": f"O{i:04d}",
        "UserID": f"U{rng.integers(1, 120):03d}",
        "City": rng.choice(cities),
        "Amount": amount,
        "Quantity": qty,
        "PayMethod": rng.choice(pays),
        "DeliveryDays": days,
        "OrderDate": pd.Timestamp("2024-01-01") + pd.Timedelta(days=int(rng.integers(0, 180))),
    }
    rows.append(row)
df = pd.DataFrame(rows)

# 注入脏数据：部分金额写成 '¥xxx' 字符串、部分日期缺格式、注入 NaN、重复行
dirty_idx = rng.choice(n, size=25, replace=False)
for j, idx in enumerate(dirty_idx[:15]):
    df.loc[idx, "Amount"] = f"¥{df.loc[idx, 'Amount']:.2f}"
df.loc[dirty_idx[15:20], "Amount"] = np.nan
df.loc[dirty_idx[20:23], "Quantity"] = np.nan
df.loc[dirty_idx[23:25], "City"] = np.nan

# 注入 6 条完全重复行 + 4 条 OrderID 相同但内容不同的行（练 drop_duplicates(subset=)）
dup_rows = df.sample(6, random_state=7)
oid_conflict = df.sample(4, random_state=11).copy()
oid_conflict["Amount"] = [999.99, 888.88, 777.77, 666.66]
df = pd.concat([df, dup_rows, oid_conflict], ignore_index=True)

df = df.sample(frac=1.0, random_state=3).reset_index(drop=True)  # 打乱顺序
df.to_csv(os.path.join(out_dir, "orders.csv"), index=False, encoding="utf-8-sig")
print("orders.csv:", df.shape)

# ---------- members.csv：会员运营数据，用于条件新列/分箱/占比 ----------
m = 200
levels = ["普通会员", "银卡会员", "金卡会员", "钻石会员"]
rows = []
for i in range(1, m + 1):
    age = int(rng.integers(18, 75))
    spend = float(np.round(rng.uniform(100, 50000), 2))
    freq = int(rng.integers(0, 60))
    level = "普通会员" if spend < 5000 else "银卡会员" if spend < 15000 else "金卡会员" if spend < 30000 else "钻石会员"
    churned = 1 if (freq < 5 and spend < 8000) else (0 if rng.random() > 0.15 else 1)
    rows.append({
        "MemberID": f"M{i:04d}",
        "Age": age,
        "AnnualSpend": spend,
        "VisitFrequency": freq,
        "MemberLevel": level,
        "Churned": churned,
    })
mdf = pd.DataFrame(rows)
mdf.loc[rng.choice(m, size=8, replace=False), "Age"] = np.nan  # 少量缺失，练 fillna
mdf.to_csv(os.path.join(out_dir, "members.csv"), index=False, encoding="utf-8-sig")
print("members.csv:", mdf.shape)
