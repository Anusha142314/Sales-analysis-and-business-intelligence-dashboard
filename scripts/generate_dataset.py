"""Generate a reproducible synthetic sales dataset for this portfolio project."""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1800
products = {
    "Technology": ["Laptop", "Phone", "Monitor", "Keyboard", "Headphones"],
    "Furniture": ["Chair", "Desk", "Bookcase", "Lamp", "Sofa"],
    "Office Supplies": ["Notebook", "Pen Set", "Folder", "Paper", "Stapler"],
}
categories = rng.choice(list(products), n, p=[.35,.30,.35])
names = [rng.choice(products[c]) for c in categories]
unit_price = {"Laptop":65000,"Phone":28000,"Monitor":15000,"Keyboard":1800,"Headphones":3200,
 "Chair":8500,"Desk":12000,"Bookcase":9500,"Lamp":2200,"Sofa":32000,
 "Notebook":120,"Pen Set":250,"Folder":90,"Paper":350,"Stapler":400}
quantity = rng.integers(1, 6, n)
discount = rng.choice([0,.05,.10,.15,.20], n, p=[.35,.2,.2,.15,.1])
sales = np.array([unit_price[p] for p in names]) * quantity * (1-discount)
cost_rate = rng.uniform(.55,.88,n)
profit = sales * (1-cost_rate)
dates = pd.to_datetime("2024-01-01") + pd.to_timedelta(rng.integers(0,730,n), unit="D")
df = pd.DataFrame({
 "Order_ID":[f"ORD-{i:05d}" for i in range(1,n+1)],
 "Order_Date":dates.strftime("%Y-%m-%d"),
 "Customer_ID":[f"CUST-{x:04d}" for x in rng.integers(1,401,n)],
 "Segment":rng.choice(["Consumer","Corporate","Small Business"],n,p=[.55,.30,.15]),
 "Region":rng.choice(["North","South","East","West","Central"],n),
 "Category":categories,"Product":names,"Quantity":quantity,
 "Sales":sales.round(2),"Discount":discount,"Profit":profit.round(2)
})
out=Path(__file__).resolve().parents[1]/"data"/"sales_data.csv"
out.parent.mkdir(parents=True,exist_ok=True)
df.to_csv(out,index=False)
print(f"Created {len(df)} synthetic records: {out}")
