import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

N = 50000

# ------------------------
# Helpers
# ------------------------
def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

salespeople = ["John Smith","Sarah Lee","Ali Khan","Emma Brown","Liam Chen"]
customer_types = ["Residential","Commercial"]
statuses = ["Order","Quote","Lost"]

start_date = datetime(2024,1,1)
end_date = datetime(2025,12,31)

# ------------------------
# SALES EXPORT
# ------------------------
sales = []
for i in range(N):
    order_id = random.randint(100000,200000)
    quote_id = f"Q{random.randint(100000,200000)}"
    
    revenue = np.random.lognormal(mean=9, sigma=1.2)
    gp = revenue * random.uniform(0.15,0.4)
    
    # Inject negatives (returns)
    if random.random() < 0.02:
        revenue *= -1
        gp *= -1
    
    # Currency mess
    if random.random() < 0.5:
        revenue = f"${revenue:,.2f}"
        gp = f"${gp:,.2f}"
    else:
        revenue = f"{revenue:,.2f}"
        gp = f"({abs(gp):,.2f})" if random.random()<0.05 else f"{gp:,.2f}"
    
    sales.append([
        order_id,
        quote_id if random.random()>0.05 else "",  # missing QuoteID
        random.choice(salespeople),
        revenue,
        gp,
        random_date(start_date,end_date).strftime(random.choice(["%Y-%m-%d","%d/%m/%Y","%d-%b-%y"]))
    ])

sales_df = pd.DataFrame(sales, columns=[
    "Order Id","Quote #","Rep Name","Total Revenue","G P","Date Ordered"
])

sales_df.to_csv("sales_export.csv", index=False)

# ------------------------
# CUSTOMER TYPE EXPORT
# ------------------------
cust = []
for order_id in sales_df["Order Id"]:
    cust.append([
        order_id,
        random.choice(customer_types),
        random.choice(statuses),
        "Yes" if random.random()<0.01 else "No"
    ])

cust_df = pd.DataFrame(cust, columns=["OrderID","Customer Type","Order Status","Cancelled"])
cust_df.to_csv("customer_type_export.csv", index=False)

# ------------------------
# QUOTES EXPORT
# ------------------------
quotes = []
for _, row in sales_df.sample(frac=0.7).iterrows():  # not all quotes convert
    quote_date = random_date(start_date,end_date)
    order_date = quote_date + timedelta(days=random.randint(0,60))
    
    quotes.append([
        row["Quote #"],
        row["Order Id"],
        random.choice(["Order","Lost","Quote"]),
        quote_date.strftime("%Y-%m-%d"),
        order_date.strftime("%Y-%m-%d") if random.random()>0.2 else ""
    ])

quotes_df = pd.DataFrame(quotes, columns=["QuoteID","OrderID","Status","Quote Date","Order Date"])
quotes_df.to_csv("quotes_export.csv", index=False)

print("🔥 50K INDUSTRY DATASET GENERATED")
