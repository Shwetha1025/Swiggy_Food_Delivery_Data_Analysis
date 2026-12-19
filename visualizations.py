import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Swiggy Food Delivery Data Analysis (2).csv")

# Set visualization style
sns.set_theme(style="whitegrid")

# 1. Top 10 Cities by Orders
plt.figure(figsize=(10, 6))
city_orders = df["City"].value_counts().head(10)
sns.barplot(x=city_orders.values, y=city_orders.index)
plt.title("Top 10 Cities by Food Delivery Orders")
plt.xlabel("Number of Orders")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("top_cities.png")
plt.show()

# 2. Food Category Distribution
plt.figure(figsize=(10, 6))
food_orders = df["Food_Category"].value_counts()
sns.barplot(x=food_orders.values, y=food_orders.index)
plt.title("Food Category Distribution")
plt.xlabel("Number of Orders")
plt.ylabel("Food Category")
plt.tight_layout()
plt.savefig("food_categories.png")
plt.show()

# 3. Order Status Distribution
plt.figure(figsize=(8, 6))
df["Order_Status"].value_counts().plot(
    kind="pie", autopct="%1.1f%%", startangle=90
)
plt.title("Order Status Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("order_status.png")
plt.show()

# 4. Payment Method Distribution
plt.figure(figsize=(9, 6))
payment_orders = df["Payment_Method"].value_counts()
sns.barplot(x=payment_orders.index, y=payment_orders.values)
plt.title("Payment Method Distribution")
plt.xlabel("Payment Method")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("payment_methods.png")
plt.show()

print("ALL VISUALIZATIONS CREATED SUCCESSFULLY!")