import sqlite3
import pandas as pd

orders = pd.read_csv("orders_clean.csv")
con = sqlite3.connect("qc.db")
orders.to_sql("orders_clean", con, if_exists="replace", index=False)

delivered = orders[orders["status"] == "delivered"]
minutes = delivered["delivery_minutes"]

print("A2")
print("Compliance with <= 10:", round((minutes <= 10).mean() * 100, 2))
print("Compliance with < 10:", round((minutes < 10).mean() * 100, 2))
print("Orders at exactly 10.0:", (minutes == 10).sum())

print("\nA3 using SQL")
for name in ["overall", "city", "week"]:
    with open(f"sql/a3_{name}.sql") as f:
        print(pd.read_sql(f.read(), con).to_string(index=False))

print("\nA3 using pandas")
print("Overall:", round((minutes <= 10).mean() * 100, 2))
on_time = delivered["delivery_minutes"] <= 10
print((on_time.groupby(delivered["city"]).mean() * 100).round(2).to_string())

def show(name):
    with open(f"sql/{name}.sql") as f:
        print(pd.read_sql(f.read(), con).to_string(index=False))

print("\nB1")
show("b1_daypart")
print("\nB2")
show("b2_cluster")

d = delivered.copy()
hour = pd.to_datetime(d["order_ts"]).dt.hour
d["on_time"] = d["delivery_minutes"] <= 10
d["late"] = ~d["on_time"]
d["time"] = hour.between(19, 21).map({True: "Evening", False: "Other"})
d["day_part"] = pd.cut(hour, [6, 10, 14, 18, 21, 23],
                       labels=["Morning", "Midday", "Afternoon", "Evening", "Night"]).astype(str)

print("\nB3")
print((d.groupby("category")["on_time"].mean() * 100).round(2).sort_values().to_string())
for column in ["city", "time"]:
    print((d.pivot_table(index="category", columns=column, values="on_time") * 100).round(2).to_string())

print("\nB4")
rate = d["late"].mean()
for keys in [["day_part"], ["cluster"], ["city", "category"]]:
    g = d.groupby(keys)["late"].agg(["size", "sum"])
    g["excess_late"] = g["sum"] - g["size"] * rate
    g["on_time"] = 100 - 100 * g["sum"] / g["size"]
    print(g.sort_values("excess_late", ascending=False).head(1).round(2).to_string())

print("\nB5")
eve = d["time"] == "Evening"
mum = d["city"] == "Mumbai"
fv = d["category"] == "Fruits & Vegetables"
ice = d["category"] == "Ice Cream & Frozen"
gro = d["category"] == "Grocery & Staples"
wf = d["cluster"] == "Whitefield"

def interval(name, a, b):
    x, y = d[a]["delivery_minutes"], d[b]["delivery_minutes"]
    gap = x.mean() - y.mean()
    se = (x.var() / len(x) + y.var() / len(y)) ** 0.5
    print(f"{name}: gap {gap:.2f}, 95% CI {gap - 1.96 * se:.2f} to {gap + 1.96 * se:.2f}")

interval("Evening vs other day-parts", eve, ~eve)
interval("Whitefield vs other clusters", wf, ~wf)
interval("Mumbai F&V vs other Mumbai", mum & fv, mum & ~fv)
interval("Ice Cream vs Grocery, all hours", ice, gro)
interval("Ice Cream vs Grocery, outside Evening", ice & ~eve, gro & ~eve)

print("\nE3")
show("e3_distance")
