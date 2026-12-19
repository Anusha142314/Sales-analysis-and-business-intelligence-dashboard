"""Generate a reproducible 1,800-row synthetic sales dataset for this BI project."""
from pathlib import Path
import numpy as np
import pandas as pd

SEED, ROWS = 42, 1800
PRODUCTS = {
 "Technology":["Laptop","Phone","Monitor","Keyboard","Headphones"],
 "Furniture":["Chair","Desk","Bookcase","Lamp","Sofa"],
 "Office Supplies":["Notebook","Pen Set","Folder","Paper","Stapler"],
}
PRICES={"Laptop":65000,"Phone":28000,"Monitor":15000,"Keyboard":1800,"Headphones":3200,
 "Chair":8500,"Desk":12000,"Bookcase":9500,"Lamp":2200,"Sofa":32000,
 "Notebook":120,"Pen Set":250,"Folder":90,"Paper":350,"Stapler":400}

def generate_dataset(rows=ROWS, seed=SEED):
    rng=np.random.default_rng(seed)
    categories=rng.choice(list(PRODUCTS),rows,p=[.35,.30,.35])
    product=[rng.choice(PRODUCTS[c]) for c in categories]
    quantity=rng.integers(1,6,rows)
    discount=rng.choice([0,.05,.10,.15,.20],rows,p=[.35,.20,.20,.15,.10])
    sales=np.array([PRICES[p] for p in product])*quantity*(1-discount)
    profit=sales*(1-rng.uniform(.55,.88,rows))
    dates=pd.to_datetime("2024-01-01")+pd.to_timedelta(rng.integers(0,730,rows),unit="D")
    return pd.DataFrame({
      "Order_ID":[f"ORD-{i:05d}" for i in range(1,rows+1)],
      "Order_Date":dates.strftime("%Y-%m-%d"),
      "Customer_ID":[f"CUST-{i:04d}" for i in rng.integers(1,401,rows)],
      "Segment":rng.choice(["Consumer","Corporate","Small Business"],rows,p=[.55,.30,.15]),
      "Region":rng.choice(["North","South","East","West","Central"],rows),
      "Category":categories,"Product":product,"Quantity":quantity,
      "Sales":sales.round(2),"Discount":discount,"Profit":profit.round(2)
    })

if __name__=="__main__":
    output=Path(__file__).resolve().parents[1]/"data"/"sales_data.csv"
    output.parent.mkdir(parents=True,exist_ok=True)
    data=generate_dataset()
    data.to_csv(output,index=False)
    print(f"Generated {len(data):,} rows at {output}")
