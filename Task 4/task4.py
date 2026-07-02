# ============================================================
# TASK 04 - BUSINESS INSIGHTS REPORT (EDA)
# Marketing Campaign Dataset
# ============================================================

# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use("ggplot")

# ============================================================
# 1. Load Dataset
# ============================================================

df = pd.read_csv("marketing_campaign.csv", sep=";")

print("="*60)
print("First Five Records")
print(df.head())

print("\nDataset Shape:", df.shape)

# ============================================================
# 2. Data Cleaning
# ============================================================

print("\nMissing Values")
print(df.isnull().sum())

# Fill missing Income values
df["Income"] = df["Income"].fillna(df["Income"].median())

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Convert Date column
df["Dt_Customer"] = pd.to_datetime(df["Dt_Customer"])

print("\nDataset Information")
print(df.info())

# ============================================================
# 3. Feature Engineering
# ============================================================

df["TotalSpend"] = (
    df["MntWines"]
    + df["MntFruits"]
    + df["MntMeatProducts"]
    + df["MntFishProducts"]
    + df["MntSweetProducts"]
    + df["MntGoldProds"]
)

df["TotalPurchases"] = (
    df["NumWebPurchases"]
    + df["NumCatalogPurchases"]
    + df["NumStorePurchases"]
)

# ============================================================
# 4. Descriptive Statistics
# ============================================================

print("\nSummary Statistics")
print(df.describe())

# ============================================================
# 5. Correlation Heatmap
# ============================================================

plt.figure(figsize=(12,8))

sns.heatmap(
    df.corr(numeric_only=True),
    cmap="Blues"
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig("correlation_heatmap.png")

plt.show()

# ============================================================
# 6. Marketing Channel Performance
# ============================================================

channels = {
    "Store": df["NumStorePurchases"].sum(),
    "Web": df["NumWebPurchases"].sum(),
    "Catalog": df["NumCatalogPurchases"].sum()
}

plt.figure(figsize=(7,5))

plt.bar(channels.keys(), channels.values())

plt.title("Marketing Channel Performance")

plt.xlabel("Channel")

plt.ylabel("Purchases")

plt.tight_layout()

plt.savefig("marketing_channel_performance.png")

plt.show()

# ============================================================
# 7. Purchase Channel Share
# ============================================================

plt.figure(figsize=(6,6))

plt.pie(
    channels.values(),
    labels=channels.keys(),
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Purchase Channel Share")

plt.savefig("channel_share.png")

plt.show()

# ============================================================
# 8. Income Distribution
# ============================================================

plt.figure(figsize=(8,5))

sns.histplot(df["Income"], bins=30)

plt.title("Income Distribution")

plt.tight_layout()

plt.savefig("income_distribution.png")

plt.show()

# ============================================================
# 9. Total Spending Distribution
# ============================================================

plt.figure(figsize=(8,5))

sns.histplot(df["TotalSpend"], bins=30)

plt.title("Total Customer Spending")

plt.tight_layout()

plt.savefig("total_spending.png")

plt.show()

# ============================================================
# 10. Income vs Spending
# ============================================================

plt.figure(figsize=(8,6))

sns.scatterplot(
    data=df,
    x="Income",
    y="TotalSpend"
)

plt.title("Income vs Total Spending")

plt.tight_layout()

plt.savefig("income_vs_spending.png")

plt.show()

# ============================================================
# 11. Top Product Categories
# ============================================================

product_sales = {
    "Wine": df["MntWines"].sum(),
    "Fruits": df["MntFruits"].sum(),
    "Meat": df["MntMeatProducts"].sum(),
    "Fish": df["MntFishProducts"].sum(),
    "Sweet": df["MntSweetProducts"].sum(),
    "Gold": df["MntGoldProds"].sum()
}

plt.figure(figsize=(8,5))

plt.bar(product_sales.keys(), product_sales.values())

plt.title("Product Category Spending")

plt.tight_layout()

plt.savefig("product_spending.png")

plt.show()

# ============================================================
# 12. Save Cleaned Dataset
# ============================================================

df.to_csv(
    "marketing_campaign_cleaned.csv",
    index=False
)

print("\nCleaned dataset exported successfully.")

# ============================================================
# 13. Business Insights
# ============================================================

print("\n" + "="*60)
print("BUSINESS INSIGHTS REPORT")
print("="*60)

print("""
1. Store purchases are the highest among all channels.

2. Web purchases are the second highest.

3. Catalog purchases contribute the least.

4. Higher-income customers generally spend more.

5. Wine products contribute the highest revenue.

6. Marketing campaigns should target high-spending customers.

7. Increase investment in Store and Web marketing.

8. Improve Catalog campaigns using personalized offers.

9. Focus on customer retention and loyalty programs.

10. Continue monitoring ROI across all channels.
""")

print("="*60)
print("TASK COMPLETED SUCCESSFULLY")
print("="*60)