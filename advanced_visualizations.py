import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Swiggy Food Delivery Data Analysis (2).csv")

sns.set_theme(style="whitegrid")

print("CREATING ADVANCED VISUALIZATIONS...")

# 1. Revenue by City
city_revenue = df.groupby("City")["Order_Value"].sum()
city_revenue = city_revenue.sort_values(ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x=city_revenue.values, y=city_revenue.index)
plt.title("Revenue by City")
plt.xlabel("Total Revenue (Rs.)")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("revenue_by_city.png")
plt.show()

# 2. Revenue by Food Category
food_revenue = df.groupby("Food_Category")["Order_Value"].sum()
food_revenue = food_revenue.sort_values(ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x=food_revenue.values, y=food_revenue.index)
plt.title("Revenue by Food Category")
plt.xlabel("Total Revenue (Rs.)")
plt.ylabel("Food Category")
plt.tight_layout()
plt.savefig("revenue_by_category.png")
plt.show()

# 3. Average Delivery Time by City
delivery = df.groupby("City")["Delivery_Time"].mean()
delivery = delivery.sort_values(ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x=delivery.values, y=delivery.index)
plt.title("Average Delivery Time by City")
plt.xlabel("Delivery Time (Minutes)")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("delivery_time_by_city.png")
plt.show()

# 4. Average Rating by Food Category
ratings = df.groupby("Food_Category")["Rating"].mean()
ratings = ratings.sort_values(ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x=ratings.values, y=ratings.index)
plt.title("Average Customer Rating by Food Category")
plt.xlabel("Average Rating")
plt.ylabel("Food Category")
plt.xlim(0, 5)
plt.tight_layout()
plt.savefig("ratings_by_category.png")
plt.show()

print("\nALL ADVANCED CHARTS CREATED SUCCESSFULLY!")
