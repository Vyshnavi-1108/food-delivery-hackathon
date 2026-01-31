import pandas as pd
import sqlite3

print("Loading orders.csv...")
orders = pd.read_csv("orders.csv")

print("Loading users.json...")
users = pd.read_json("users.json")

print("Creating database from restaurants.sql...")

# Create database
conn = sqlite3.connect("restaurants.db")
cursor = conn.cursor()

# Read SQL file
with open("restaurants.sql", "r", encoding="utf-8") as f:
    sql_script = f.read()

# Execute SQL script
cursor.executescript(sql_script)
conn.commit()

print("Loading restaurant table...")
restaurants = pd.read_sql("SELECT * FROM restaurants", conn)

print("Merging datasets...")
df = orders.merge(users, on="user_id", how="left")
df = df.merge(restaurants, on="restaurant_id", how="left")

print("Saving final_food_delivery_dataset.csv...")
df.to_csv("final_food_delivery_dataset.csv", index=False)

print("SUCCESS 🎉 Final dataset created")