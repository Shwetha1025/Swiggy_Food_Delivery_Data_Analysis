import pandas as pd

# Load dataset
df = pd.read_csv("Swiggy Food Delivery Data Analysis (2).csv")

print("=" * 60)
print("SWIGGY FOOD DELIVERY - ADVANCED DATA ANALYSIS")
print("=" * 60)

# 1. Revenue by City
print("\n1. TOP 10 CITIES BY REVENUE")
city_revenue = df.groupby("City")["Order_Value"].sum()
print(city_revenue.sort_values(ascending=False).head(10).round(2))

# 2. Revenue by Food Category
print("\n2. REVENUE BY FOOD CATEGORY")
food_revenue = df.groupby("Food_Category")["Order_Value"].sum()
print(food_revenue.sort_values(ascending=False).round(2))

# 3. Average Delivery Time by City
print("\n3. AVERAGE DELIVERY TIME BY CITY")
city_delivery = df.groupby("City")["Delivery_Time"].mean()
print(city_delivery.sort_values(ascending=False).round(2))

# 4. Average Rating by Food Category
print("\n4. CUSTOMER RATINGS BY FOOD CATEGORY")
food_rating = df.groupby("Food_Category")["Rating"].mean()
print(food_rating.sort_values(ascending=False).round(2))

# 5. Order Status Percentages
print("\n5. ORDER STATUS PERCENTAGES")
status_percentage = (
    df["Order_Status"].value_counts(normalize=True) * 100
)
print(status_percentage.round(2))

# 6. Revenue by Payment Method
print("\n6. REVENUE BY PAYMENT METHOD")
payment_revenue = df.groupby("Payment_Method")["Order_Value"].sum()
print(payment_revenue.sort_values(ascending=False).round(2))

# 7. Delivery Time Analysis
print("\n7. DELIVERY TIME ANALYSIS")
print("Minimum:", df["Delivery_Time"].min(), "minutes")
print("Maximum:", df["Delivery_Time"].max(), "minutes")
print("Average:", round(df["Delivery_Time"].mean(), 2), "minutes")

# 8. Discount Analysis
print("\n8. DISCOUNT ANALYSIS")
print("Total Discount:", round(df["Discount"].sum(), 2))
print("Average Discount:", round(df["Discount"].mean(), 2))

print("\nADVANCED DATA ANALYSIS COMPLETED SUCCESSFULLY!")