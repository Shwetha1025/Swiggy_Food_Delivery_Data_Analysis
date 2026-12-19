import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Project Title
print("=" * 60)
print("SWIGGY FOOD DELIVERY DATA ANALYSIS")
print("=" * 60)

# Load the dataset
file_path = "Swiggy Food Delivery Data Analysis (2).csv"

df = pd.read_csv(file_path)

# Display dataset information
print("\n1. DATASET LOADED SUCCESSFULLY")

print("\n2. DATASET DIMENSIONS")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n3. COLUMN NAMES")
print(df.columns.tolist())

print("\n4. FIRST FIVE RECORDS")
print(df.head())

print("\n5. DATASET INFORMATION")
df.info()

print("\n6. MISSING VALUES")
print(df.isnull().sum())

print("\n7. DUPLICATE RECORDS")
print(df.duplicated().sum())

print("\nDATASET INSPECTION COMPLETED!")
# ==========================================
# 8. EXPLORATORY DATA ANALYSIS
# ==========================================

print("\n" + "=" * 60)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# Statistical summary
print("\n1. NUMERICAL SUMMARY")
print(df.describe())

# City-wise orders
print("\n2. TOP 10 CITIES BY ORDERS")
print(df["City"].value_counts().head(10))

# Food category analysis
print("\n3. FOOD CATEGORY DISTRIBUTION")
print(df["Food_Category"].value_counts())

# Restaurant analysis
print("\n4. TOP 10 RESTAURANTS")
print(df["Restaurant_Name"].value_counts().head(10))

# Order status analysis
print("\n5. ORDER STATUS DISTRIBUTION")
print(df["Order_Status"].value_counts())

# Payment method analysis
print("\n6. PAYMENT METHOD DISTRIBUTION")
print(df["Payment_Method"].value_counts())

# Convert Order_Date into datetime
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], errors="coerce"
)

print("\n7. ORDER DATE RANGE")
print("Earliest Date:", df["Order_Date"].min())
print("Latest Date:", df["Order_Date"].max())
print("Invalid Dates:", df["Order_Date"].isna().sum())

print("\nEDA COMPLETED SUCCESSFULLY!")