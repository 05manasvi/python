import pandas as pd
e
data = {
    "product": ["Laptop", "Mouse", "Keyboard"],
    "category": ["electronics", "office supplies", "stationary"],
    "Quantity": [10, 20, 30],
    "price": [100, 200, 150]
}

df = pd.DataFrame(data, index=["day1", "day2", "day3"])

print(df)

# Calculate revenue
df["revenue"] = df["Quantity"] * df["price"]

print(df)

# Create category based on price
df["price_category"] = df["price"].apply(
    lambda x: "premium" if x > 100
    else "medium" if x >= 30
    else "budget"
)

print(df[["product", "price", "price_category"]])

# Calculate discount and discounted price
# 10% discount on all

df["discount"] = df["price"] * 0.10
df["disc_price"] = df["price"] - df["discount"]

print(df[[
    "product",
    "price",
    "discount",
    "disc_price"
]])

# Discount according to product category

disc_rates = {
    "electronics": 0.10,
    "furniture": 0.15,
    "office supplies": 0.15,
    "stationary": 0.08
}

df["discount_rate"] = df["category"].map(disc_rates)

df["final_price"] = df["price"] * (1 - df["discount_rate"])

print(df[[
    "product",
    "category",
    "price",
    "discount_rate",
    "final_price"
]])