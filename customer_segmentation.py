import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("=" * 50)
print("CUSTOMER SEGMENTATION ANALYSIS")
print("=" * 50)

# Customer Data
data = {
    "Customer_ID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Age": [22, 25, 47, 52, 46, 56, 23, 27, 35, 40],
    "Income": [25000, 30000, 80000, 90000, 85000, 95000, 28000, 32000, 60000, 70000],
    "Spending": [80, 75, 20, 15, 25, 10, 85, 70, 50, 40]
}

# Create DataFrame
df = pd.DataFrame(data)
print("\nCustomer Dataset:")
print(df)
print("\nTotal Customers:", len(df))

# Basic Statistics
print("\nDataset Statistics:")
print(df.describe())
print("\nAverage Age:", round(df["Age"].mean(), 2))
print("Average Income:", round(df["Income"].mean(), 2))
print("Average Spending:", round(df["Spending"].mean(), 2))

# Customer Segmentation
conditions = [
    (df["Income"] < 40000) & (df["Spending"] > 60),
    (df["Income"] > 70000) & (df["Spending"] < 30),
    (df["Spending"] >= 30) & (df["Spending"] <= 60)
]
segments = [
    "High Spending Low Income",
    "High Income Low Spending",
    "Average Customers"
]
df["Segment"] = np.select(conditions, segments, default="Others")
print("\nSegmented Customers:")
print(df)

# Count Customers in Each Segment
segment_count = df["Segment"].value_counts()
print("\nCustomer Count by Segment:")
for segment, count in segment_count.items():
    print(segment, ":", count)

# Average Details by Segment
summary = df.groupby("Segment")[["Age", "Income", "Spending"]].mean().round(2)
print("\nAverage Details by Segment:")
for segment in summary.index:
    print("\nSegment:", segment)
    print("Average Age:", summary.loc[segment, "Age"])
    print("Average Income:", summary.loc[segment, "Income"])
    print("Average Spending:", summary.loc[segment, "Spending"])

# Highest Spending Customer
highest = df.loc[df["Spending"].idxmax()]
print("\nHighest Spending Customer:")
print("Customer ID:", highest["Customer_ID"])
print("Age:", highest["Age"])
print("Income:", highest["Income"])
print("Spending:", highest["Spending"])
print("Segment:", highest["Segment"])

# Lowest Spending Customer
lowest = df.loc[df["Spending"].idxmin()]
print("\nLowest Spending Customer:")
print("Customer ID:", lowest["Customer_ID"])
print("Age:", lowest["Age"])
print("Income:", lowest["Income"])
print("Spending:", lowest["Spending"])
print("Segment:", lowest["Segment"])

# Pie Chart
plt.figure(figsize=(7, 7))
plt.pie(
    segment_count.values,
    labels=segment_count.index,
    autopct="%1.1f%%"
)
plt.title("Customer Segment Distribution")
plt.show()

# Bar Chart
plt.figure(figsize=(8, 5))
plt.bar(segment_count.index, segment_count.values)
plt.title("Number of Customers in Each Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=15)
plt.show()
