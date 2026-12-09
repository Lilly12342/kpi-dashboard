import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 600
end = pd.Timestamp("2026-12-08")
dates = pd.date_range(end=end, periods=30, freq="D")

regions = ["North", "South", "East", "West"]
categories = {"Electronics": (80, 400), "Clothing": (20, 120), "Home & Garden": (15, 200),
              "Sports": (25, 180), "Books": (8, 45)}
cat = rng.choice(list(categories), n)
df = pd.DataFrame({
    "order_id": [f"ORD-{10001+i}" for i in range(n)],
    "date": rng.choice(dates, n),
    "region": rng.choice(regions, n),
    "category": cat,
    "quantity": rng.integers(1, 5, n),
})
df["unit_price"] = [round(rng.uniform(*categories[c]), 2) for c in cat]
df["revenue"] = (df["quantity"] * df["unit_price"]).round(2)
df = df.sort_values("date").reset_index(drop=True)
df["date"] = df["date"].dt.date
df.to_csv("sales_data.csv", index=False)
print(df.head(), len(df))
