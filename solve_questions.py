import pandas as pd

df = pd.read_csv("final_food_delivery_dataset.csv")


gold_df = df[df["membership"] == "Gold"]

city_revenue = (
    gold_df
    .groupby("city")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(city_revenue)




gold_city_revenue = (
    df[df["membership"] == "Gold"]
    .groupby("city")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(gold_city_revenue)

top_city = gold_city_revenue.index[0]

orders_top_city = df[
    (df["membership"] == "Gold") &
    (df["city"] == top_city)
]

print(len(orders_top_city))

import pandas as pd

df = pd.read_csv("final_food_delivery_dataset.csv")

cuisine_avg = (
    df
    .groupby("cuisine")["total_amount"]
    .mean()
    .sort_values(ascending=False)
)

print(cuisine_avg)




user_totals = (
    df.groupby("user_id")["total_amount"]
    .sum()
)

count_users = (user_totals > 1000).sum()
print(count_users)



bins = [3.0, 3.5, 4.0, 4.5, 5.0]
labels = ["3.0–3.5", "3.6–4.0", "4.1–4.5", "4.6–5.0"]

df["rating_range"] = pd.cut(df["rating"], bins=bins, labels=labels, include_lowest=True)

rating_revenue = (
    df.groupby("rating_range")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(rating_revenue)



gold_df = df[df["membership"] == "Gold"]

city_avg = (
    gold_df.groupby("city")["total_amount"]
    .mean()
    .sort_values(ascending=False)
)

print(city_avg)



cuisine_stats = (
    df.groupby("cuisine")
    .agg(
        restaurant_count=("restaurant_id", "nunique"),
        total_revenue=("total_amount", "sum")
    )
    .sort_values("restaurant_count")
)

print(cuisine_stats)



total_orders = len(df)
gold_orders = len(df[df["membership"] == "Gold"])

percentage = round((gold_orders / total_orders) * 100)
print(percentage)



restaurant_stats = (
    df.groupby("restaurant_name_x")
    .agg(
        avg_order_value=("total_amount", "mean"),
        order_count=("order_id", "count")
    )
)

filtered = restaurant_stats[restaurant_stats["order_count"] < 20]
result = filtered.sort_values("avg_order_value", ascending=False)

print(result.head())



combo_revenue = (
    df.groupby(["membership", "cuisine"])["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(combo_revenue)




df["order_date"] = pd.to_datetime(df["order_date"])
df["quarter"] = df["order_date"].dt.to_period("Q")

quarter_revenue = (
    df.groupby("quarter")["total_amount"]
    .sum()
    .sort_values(ascending=False)
)

print(quarter_revenue)




'''numerical answers'''

gold_orders = df[df["membership"] == "Gold"]
print(len(gold_orders))


hyd_revenue = df[df["city"] == "Hyderabad"]["total_amount"].sum()
print(round(hyd_revenue))


print(df["user_id"].nunique())


gold_avg = df[df["membership"] == "Gold"]["total_amount"].mean()
print(round(gold_avg, 2))


high_rating_orders = df[df["rating"] >= 4.5]
print(len(high_rating_orders))


gold_df = df[df["membership"] == "Gold"]

top_city = (
    gold_df.groupby("city")["total_amount"]
    .sum()
    .sort_values(ascending=False)
    .index[0]
)

orders_in_top_city = gold_df[gold_df["city"] == top_city]

print(top_city)
print(len(orders_in_top_city))





