import pandas as pd
import matplotlib.pyplot as plt

#=====Step 1:Load Dataset=========
df = pd.read_excel("Dataset for Data Analytics.xlsx")

print("Dataset Loaded Successfully!")

# Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Display dataset shape
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Descriptive Statistics
print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())

# Median
print("\nMedian Values:")
print(df.median(numeric_only=True))

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate Rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Top Products
print("\n===== TOP 5 PRODUCTS =====")
print(df["Product"].value_counts().head())

# Payment Methods
print("\n===== PAYMENT METHODS =====")
print(df["PaymentMethod"].value_counts())

# Order Status
print("\n===== ORDER STATUS =====")
print(df["OrderStatus"].value_counts())

# ===========Step 2: Total Price Analysis===============

print("\n===== TOTAL PRICE ANALYSIS =====")

print("Average Order Value:", df["TotalPrice"].mean())

print("Maximum Order Value:", df["TotalPrice"].max())

print("Minimum Order Value:", df["TotalPrice"].min())

# ===========Step 3:  Verify Total Price===============

df["CalculatedPrice"] = df["Quantity"] * df["UnitPrice"]

print("\n===== PRICE VALIDATION =====")
print(df[["Quantity", "UnitPrice", "TotalPrice", "CalculatedPrice"]].head())

# ===========Step 4:  Bar Chart - Top Selling Products===============

plt.figure(figsize=(8,5))

df["Product"].value_counts().plot(kind="bar", color="skyblue")

plt.title("Top Selling Products")
plt.xlabel("Product")
plt.ylabel("Number of Orders")

plt.tight_layout()

plt.tight_layout()
plt.savefig("charts/top_products.png")
plt.show()

# ===========Step 5: Pie Chart - Payment Methods===============

plt.figure(figsize=(6,6))

df["PaymentMethod"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Payment Methods")

plt.ylabel("")

plt.tight_layout()
plt.savefig("charts/payment_methods.png")
plt.show()

# ===========Step 6: Histogram - Total Price===============

plt.figure(figsize=(8,5))

plt.hist(df["TotalPrice"], bins=10)

plt.title("Distribution of Total Price")
plt.xlabel("Total Price")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("charts/total_price_histogram.png")
plt.show()

# ===========Step 7: Box Plot===============

plt.figure(figsize=(6,5))

plt.boxplot(df["TotalPrice"])

plt.title("Outlier Detection - Total Price")

plt.ylabel("Total Price")

plt.tight_layout()
plt.savefig("charts/total_price_boxplot.png")
plt.show()

# ===========Step 8: Detect Outliers Using IQR===============

Q1 = df["TotalPrice"].quantile(0.25)
Q3 = df["TotalPrice"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["TotalPrice"] < lower_limit) |
    (df["TotalPrice"] > upper_limit)
]

print("\n===== OUTLIERS =====")
print(outliers)

print("\nNumber of Outliers:", len(outliers))

# ===========Step 9: Print Key Business Insights===============

print("\n===== BUSINESS INSIGHTS =====")

print("Most Sold Product:",
      df["Product"].value_counts().idxmax())

print("Most Used Payment Method:",
      df["PaymentMethod"].value_counts().idxmax())

print("Most Common Order Status:",
      df["OrderStatus"].value_counts().idxmax())

print("Average Order Value:",
      round(df["TotalPrice"].mean(), 2))

#===========Save the Dataset========
df.to_excel("EDA_Output.xlsx", index=False)

print("\nEDA Completed Successfully!")

# ==========================
# Step 14: Generate EDA Report
# ==========================

with open("EDA_Report.txt", "w") as report:

    report.write("EXPLORATORY DATA ANALYSIS REPORT\n")
    report.write("=" * 40 + "\n\n")

    report.write(f"Total Rows: {df.shape[0]}\n")
    report.write(f"Total Columns: {df.shape[1]}\n\n")

    report.write("Column Names:\n")
    report.write(str(list(df.columns)))
    report.write("\n\n")

    report.write("Missing Values:\n")
    report.write(str(df.isnull().sum()))
    report.write("\n\n")

    report.write(f"Duplicate Rows: {df.duplicated().sum()}\n\n")

    report.write("Top 5 Products:\n")
    report.write(str(df["Product"].value_counts().head()))
    report.write("\n\n")

    report.write("Payment Methods:\n")
    report.write(str(df["PaymentMethod"].value_counts()))
    report.write("\n\n")

    report.write("Order Status:\n")
    report.write(str(df["OrderStatus"].value_counts()))
    report.write("\n\n")

    report.write("Summary Statistics:\n")
    report.write(str(df.describe()))

print("\nEDA_Report.txt created successfully!")