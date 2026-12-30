import pandas as pd

RAW_FILE = "orders_raw.csv"


def clean(raw, stores):
    orders = raw.drop_duplicates()
    orders = orders[orders["customer_id"] != "test_01"]
    return orders.drop(columns="city").merge(stores, on="store_id", how="left")


def check(raw, clean):
    no_dups = raw.drop_duplicates()
    print("Raw rows:", len(raw))
    print("Duplicates removed:", len(raw) - len(no_dups))
    print("Test records removed:", (no_dups["customer_id"] == "test_01").sum())
    print("Clean rows:", len(clean))
    print("Cancelled:", (clean["status"] == "cancelled").sum())
    print("Delivered:", (clean["status"] == "delivered").sum())


def summarize(clean):
    delivered = clean[clean["status"] == "delivered"]
    on_time = delivered["delivery_minutes"] <= 10
    print("Overall compliance:", round(on_time.mean() * 100, 2))
    for city, value in on_time.groupby(delivered["city"]).mean().items():
        print(city, "compliance:", round(value * 100, 2))
    clusters = on_time.groupby(delivered["cluster"]).mean()
    print("Worst cluster:", clusters.idxmin(), round(clusters.min() * 100, 2))


raw = pd.read_csv(RAW_FILE)
orders = clean(raw, pd.read_csv("dark_stores.csv"))
check(raw, orders)
summarize(orders)
