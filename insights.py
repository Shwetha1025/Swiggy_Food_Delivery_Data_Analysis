import pandas as pd

# Load dataset
df = pd.read_csv("Swiggy Food Delivery Data Analysis (2).csv")

print("=" * 60)
print("SWIGGY FOOD DELIVERY - BUSINESS INSIGHTS")
print("=" * 60)

# 1. Total Orders
print("\n1. TOTAL ORDERS")
print("Total Orders:", len(df))

# 2. Total Revenue
print("\n2. TOTAL ORDER VALUE")
print("Total Order Value: Rs.", round(df["Order_Value"].sum(), 2))

# 3. Average Order Value
print("\n3. AVERAGE ORDER VALUE")
print("Average Order Value: Rs.", round(df["Order_Value"].mean(), 2))

# 4. Most Popular City
print("\n4. TOP CITY")
print(df["City"].value_counts().idxmax())

# 5. Most Popular Food
print("\n5. MOST POPULAR FOOD CATEGORY")
print(df["Food_Category"].value_counts().idxmax())

# 6. Most Used Payment Method
print("\n6. MOST USED PAYMENT METHOD")
print(df["Payment_Method"].value_counts().idxmax())

# 7. Average Delivery Time
print("\n7. AVERAGE DELIVERY TIME")
print(round(df["Delivery_Time"].mean(), 2), "minutes")

# 8. Average Customer Rating
print("\n8. AVERAGE CUSTOMER RATING")
print(round(df["Rating"].mean(), 2), "/ 5")

# 9. Order Status
print("\n9. ORDER STATUS")
print(df["Order_Status"].value_counts())

# 10. Average Delivery Distance
print("\n10. AVERAGE DELIVERY DISTANCE")
print(round(df["Distance_km"].mean(), 2), "KM")

print("\nBUSINESS INSIGHTS GENERATED SUCCESSFULLY!")