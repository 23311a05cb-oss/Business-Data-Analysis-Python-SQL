
import pandas as pd
from sqlalchemy import create_engine, text, URL
from getpass import getpass
# STEP 1: Load the dataset
df = pd.read_csv("superstore_sales.csv")

print("Dataset loaded successfully!")

# STEP 2: Remove extra spaces from column names
df.columns = df.columns.str.strip()

# STEP 3: Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# STEP 4: Check dataset shape
print("\nDataset Shape:")
print(df.shape)

# STEP 5: Display column names
print("\nColumn Names:")
print(df.columns.tolist())

# STEP 6: Display dataset information
print("\nDataset Information:")
df.info()

# STEP 7: Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# STEP 8: Check duplicate records
print("\nDuplicates before cleaning:")
print(df.duplicated().sum())

# STEP 9: Remove duplicates
df = df.drop_duplicates()

print("\nDuplicates after cleaning:")
print(df.duplicated().sum())

# STEP 10: Display original data types
print("\nOriginal Data Types:")
print(df.dtypes)

# STEP 11: Convert Order Date
if "Order Date" in df.columns:
    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )
    print("\nOrder Date converted successfully!")

else:
    print("\nOrder Date column not found!")

# STEP 12: Convert Ship Date only if available
if "Ship Date" in df.columns:
    df["Ship Date"] = pd.to_datetime(
        df["Ship Date"], errors="coerce"
    )
    print("Ship Date converted successfully!")

else:
    print("Ship Date column not found. Skipping conversion.")

# STEP 13: Display updated data types
print("\nUpdated Data Types:")
print(df.dtypes)

# STEP 14: Check missing values after date conversion
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# STEP 15: Save cleaned dataset
df.to_csv("cleaned_superstore.csv", index=False)

print("\nCleaned dataset saved successfully!")


# STEP 16: Business Data Analysis

print("\n--- BUSINESS PERFORMANCE ANALYSIS ---")

# Total Sales
total_sales = df["Sales"].sum()
print("Total Sales:", total_sales)

# Average Sales
average_sales = df["Sales"].mean()
print("Average Sales:", average_sales)

# Total Profit
total_profit = df["Profit"].sum()
print("Total Profit:", total_profit)

# Average Profit
average_profit = df["Profit"].mean()
print("Average Profit:", average_profit)

# Total Quantity Sold
total_quantity = df["Quantity"].sum()
print("Total Quantity Sold:", total_quantity)

# Total Records
total_records = len(df)
print("Total Records:", total_records)

# STEP 17: Sales by Category

print("\n--- SALES BY CATEGORY ---")

category_sales = df.groupby("Category")["Sales"].sum()

print(category_sales.sort_values(ascending=False))

# STEP 18: Profit by Category

print("\n--- PROFIT BY CATEGORY ---")

category_profit = df.groupby("Category")["Profit"].sum()

print(category_profit.sort_values(ascending=False))

# STEP 19: Sales by Region

print("\n--- SALES BY REGION ---")

region_sales = df.groupby("Region")["Sales"].sum()

print(region_sales.sort_values(ascending=False))

# STEP 20: Profit by Region

print("\n--- PROFIT BY REGION ---")

region_profit = df.groupby("Region")["Profit"].sum()

print(region_profit.sort_values(ascending=False))

# STEP 21: Sales by Segment

print("\n--- SALES BY CUSTOMER SEGMENT ---")

segment_sales = df.groupby("Segment")["Sales"].sum()

print(segment_sales.sort_values(ascending=False))

# STEP 22: Profit by Customer Segment

print("\n--- PROFIT BY CUSTOMER SEGMENT ---")

segment_profit = df.groupby("Segment")["Profit"].sum()

print(segment_profit.sort_values(ascending=False).round(2).to_string())

# STEP 23: Top 10 Profitable Sub-Categories

print("\n--- TOP 10 PROFITABLE SUB-CATEGORIES ---")

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

top_10_profit = subcategory_profit.sort_values(
    ascending=False
).head(10)

print(top_10_profit.round(2).to_string())

# STEP 24: 10 Least Profitable Sub-Categories

print("\n--- 10 LEAST PROFITABLE SUB-CATEGORIES ---")

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

least_profitable = subcategory_profit.sort_values(
    ascending=True
).head(10)

print(least_profitable.round(2).to_string())

# STEP 25: Sales by State

print("\n--- TOP 10 STATES BY SALES ---")

state_sales = df.groupby("State")["Sales"].sum()

top_states = state_sales.sort_values(
    ascending=False
).head(10)

print(top_states.round(2).to_string())

# STEP 26: Top 10 States by Profit

print("\n--- TOP 10 STATES BY PROFIT ---")

state_profit = df.groupby("State")["Profit"].sum()

top_profit_states = state_profit.sort_values(
    ascending=False
).head(10)

print(top_profit_states.round(2).to_string())
# STEP 27: Sales by Sub-Category

print("\n--- SALES BY SUB-CATEGORY ---")

subcategory_sales = df.groupby("Sub-Category")["Sales"].sum()

top_subcategory_sales = subcategory_sales.sort_values(
    ascending=False
).head(10)

print(top_subcategory_sales.round(2).to_string())
# STEP 28: Yearly Sales Analysis

print("\n--- YEARLY SALES ANALYSIS ---")

# Extract year from Order Date
df["Year"] = df["Order Date"].dt.year

# Calculate total sales for each year
yearly_sales = df.groupby("Year")["Sales"].sum()

print(yearly_sales.round(2).to_string())
# STEP 29: Yearly Profit Analysis

print("\n--- YEARLY PROFIT ANALYSIS ---")

yearly_profit = df.groupby("Year")["Profit"].sum()

print(yearly_profit.round(2).to_string())
import pandas as pd
import matplotlib.pyplot as plt
# STEP 30: Sales by Category Visualization

print("\n--- SALES BY CATEGORY CHART ---")

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/sales_by_category.png")
plt.show()
# STEP 31: Profit by Category Visualization

print("\n--- PROFIT BY CATEGORY CHART ---")

category_profit = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8, 5))
category_profit.plot(kind="bar")

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")

plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/profit_by_category.png")
plt.show()
# STEP 32: Sales by Region Visualization

print("\n--- SALES BY REGION CHART ---")

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/sales_by_region.png")
plt.show()
# STEP 33: Profit by Region Visualization

print("\n--- PROFIT BY REGION CHART ---")

region_profit = df.groupby("Region")["Profit"].sum()

plt.figure(figsize=(8, 5))
region_profit.plot(kind="bar")

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")

plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/profit_by_region.png")
plt.show()
# STEP 34: Sales by Customer Segment

segment_sales = df.groupby("Segment")["Sales"].sum()

plt.figure(figsize=(8, 5))
segment_sales.plot(kind="bar")

plt.title("Sales by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("charts/sales_by_segment.png")
plt.show()
# STEP 35: Profit by Customer Segment

segment_profit = df.groupby("Segment")["Profit"].sum()

plt.figure(figsize=(8, 5))
segment_profit.plot(kind="bar")

plt.title("Profit by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("charts/profit_by_segment.png")
plt.show()
# STEP 36: Top 10 Profitable Sub-Categories

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

top_10_profit = subcategory_profit.sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(10, 6))
top_10_profit.plot(kind="bar")

plt.title("Top 10 Profitable Sub-Categories")
plt.xlabel("Sub-Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/top_10_profitable_subcategories.png")
plt.show()
# STEP 37: 10 Least Profitable Sub-Categories

subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

least_10_profit = subcategory_profit.sort_values(
    ascending=True
).head(10)

plt.figure(figsize=(10, 6))
least_10_profit.plot(kind="bar")

plt.title("10 Least Profitable Sub-Categories")
plt.xlabel("Sub-Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/least_10_profitable_subcategories.png")
plt.show()
# STEP 38: Top 10 States by Sales

state_sales = df.groupby("State")["Sales"].sum()

top_10_states = state_sales.sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))
top_10_states.plot(kind="bar")

plt.title("Top 10 States by Sales")
plt.xlabel("State")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/top_10_states_by_sales.png")
plt.show()
# STEP 39: Top 10 States by Profit

state_profit = df.groupby("State")["Profit"].sum()

top_10_profit_states = state_profit.sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))
top_10_profit_states.plot(kind="bar")

plt.title("Top 10 States by Profit")
plt.xlabel("State")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/top_10_states_by_profit.png")
plt.show()
# STEP 40: Sales by Sub-Category

subcategory_sales = df.groupby("Sub-Category")["Sales"].sum()

subcategory_sales = subcategory_sales.sort_values(
    ascending=False
)

plt.figure(figsize=(12, 6))
subcategory_sales.plot(kind="bar")

plt.title("Sales by Sub-Category")
plt.xlabel("Sub-Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/sales_by_subcategory.png")
plt.show()
# STEP 41: Yearly Sales Analysis

df["Year"] = df["Order Date"].dt.year

yearly_sales = df.groupby("Year")["Sales"].sum()

plt.figure(figsize=(10, 5))
yearly_sales.plot(kind="line", marker="o")

plt.title("Yearly Sales Trend")
plt.xlabel("Year")
plt.ylabel("Total Sales")
plt.grid(True)

plt.tight_layout()
plt.savefig("charts/yearly_sales_trend.png")
plt.show()
# STEP 42: Yearly Profit Analysis

yearly_profit = df.groupby("Year")["Profit"].sum()

plt.figure(figsize=(10, 5))
yearly_profit.plot(kind="line", marker="o")

plt.title("Yearly Profit Trend")
plt.xlabel("Year")
plt.ylabel("Total Profit")
plt.grid(True)

plt.tight_layout()
plt.savefig("charts/yearly_profit_trend.png")
plt.show()
# STEP 43: Sales vs Profit Analysis

category_performance = df.groupby("Category")[["Sales", "Profit"]].sum()

category_performance.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Sales vs Profit by Category")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.legend(["Sales", "Profit"])

plt.tight_layout()
plt.savefig("charts/sales_vs_profit_by_category.png")
plt.show()
# STEP 44: Profit Margin Analysis

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

profit_margin = (total_profit / total_sales) * 100

print("\n--- PROFIT MARGIN ANALYSIS ---")
print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
print("Profit Margin:", round(profit_margin, 2), "%")
# STEP 46: FINAL DATA ANALYSIS SUMMARY

print("\n====================================")
print("     BUSINESS DATA ANALYSIS REPORT")
print("====================================")

print("\n1. DATASET INFORMATION")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

print("\n2. BUSINESS PERFORMANCE")
print("Total Sales:", round(df["Sales"].sum(), 2))
print("Total Profit:", round(df["Profit"].sum(), 2))
print("Total Quantity Sold:", df["Quantity"].sum())

print("\n3. BEST PERFORMING CATEGORY")
best_category = df.groupby("Category")["Sales"].sum().idxmax()
print("Highest Sales Category:", best_category)

print("\n4. BEST PERFORMING REGION")
best_region = df.groupby("Region")["Sales"].sum().idxmax()
print("Highest Sales Region:", best_region)

print("\n5. MOST PROFITABLE SUB-CATEGORY")
best_subcategory = df.groupby("Sub-Category")["Profit"].sum().idxmax()
print("Most Profitable Sub-Category:", best_subcategory)

print("\n6. YEAR WITH HIGHEST SALES")
best_year = df.groupby("Year")["Sales"].sum().idxmax()
print("Highest Sales Year:", best_year)

print("\n7. OVERALL PROFIT MARGIN")
profit_margin = (df["Profit"].sum() / df["Sales"].sum()) * 100
print("Profit Margin:", round(profit_margin, 2), "%")

print("\n====================================")
print("       ANALYSIS COMPLETED")
print("====================================")
# STEP 47: BUSINESS INSIGHTS AND RECOMMENDATIONS

print("\n====================================")
print("       BUSINESS INSIGHTS")
print("====================================")

print("\n1. CATEGORY INSIGHT")
print("Technology generates the highest sales and profit.")
print("Recommendation: Continue investing in Technology products.")

print("\n2. REGION INSIGHT")
print("West region generates the highest sales and profit.")
print("Recommendation: Study successful strategies in the West region.")

print("\n3. SUB-CATEGORY INSIGHT")
print("Tables, Bookcases and Supplies have negative profit.")
print("Recommendation: Review pricing, costs and discounts for these products.")

print("\n4. CUSTOMER SEGMENT INSIGHT")
print("Consumer segment contributes the highest sales and profit.")
print("Recommendation: Focus on customer satisfaction and retention.")

print("\n5. YEARLY PERFORMANCE INSIGHT")
print("Sales and profit reached their highest levels in 2017.")
print("Recommendation: Study the factors behind this growth.")

print("\n====================================")
print("     RECOMMENDATIONS COMPLETED")
print("====================================")
# STEP 48: CONNECT PYTHON WITH MYSQL

print("\n--- MYSQL CONNECTION ---")

mysql_password = getpass("Enter your MySQL root password: ")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=mysql_password,
    host="localhost",
    port=3306,
    database="business_analytics"
)

engine = create_engine(connection_url)

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT DATABASE()"))
        print("Connected to MySQL successfully!")
        print("Current Database:", result.scalar())

except Exception as e:
    print("MySQL connection failed:")
    print(e)
    # STEP 49: IMPORT CLEANED DATASET INTO MYSQL

print("\n--- IMPORTING DATA INTO MYSQL ---")

df.to_sql(
    name="superstore_sales",
    con=engine,
    if_exists="replace",
    index=False
)

print("Dataset imported into MySQL successfully!")
# STEP 50: VERIFY DATA IN MYSQL

print("\n--- VERIFYING MYSQL DATA ---")

# Check total number of records
result = pd.read_sql(
    "SELECT COUNT(*) AS total_records FROM superstore_sales",
    engine
)

print("\nTotal Records in MySQL:")
print(result)

# Display first 5 records
sample_data = pd.read_sql(
    "SELECT * FROM superstore_sales LIMIT 5",
    engine
)

print("\nFirst 5 Records from MySQL:")
print(sample_data)
# STEP 51: SQL BUSINESS ANALYSIS

print("\n--- SQL BUSINESS ANALYSIS ---")

# QUERY 1: Total Sales and Profit
query1 = """
SELECT
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore_sales;
"""

result1 = pd.read_sql(query1, engine)

print("\n1. Total Sales and Profit:")
print(result1)


# QUERY 2: Sales by Category
query2 = """
SELECT
    Category,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM superstore_sales
GROUP BY Category
ORDER BY Total_Sales DESC;
"""

result2 = pd.read_sql(query2, engine)

print("\n2. Sales by Category:")
print(result2)


# QUERY 3: Profit by Region
query3 = """
SELECT
    Region,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore_sales
GROUP BY Region
ORDER BY Total_Profit DESC;
"""

result3 = pd.read_sql(query3, engine)

print("\n3. Profit by Region:")
print(result3)
# STEP 52: ADVANCED SQL BUSINESS ANALYSIS

print("\n--- ADVANCED SQL ANALYSIS ---")

# QUERY 4: Top 10 States by Sales
query4 = """
SELECT State, ROUND(SUM(Sales), 2) AS Total_Sales
FROM superstore_sales
GROUP BY State
ORDER BY Total_Sales DESC
LIMIT 10;
"""

print("\n4. Top 10 States by Sales:")
print(pd.read_sql(query4, engine))


# QUERY 5: Loss-Making Sub-Categories

query5 = """
SELECT
    `Sub-Category`,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore_sales
GROUP BY `Sub-Category`
HAVING SUM(Profit) < 0
ORDER BY Total_Profit ASC;
"""

print("\n5. Loss-Making Sub-Categories:")
print(pd.read_sql(query5, engine))

print("\n5. Loss-Making Sub-Categories:")
print(pd.read_sql(query5, engine))


# QUERY 6: Profit by Customer Segment
query6 = """
SELECT Segment, ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore_sales
GROUP BY Segment
ORDER BY Total_Profit DESC;
"""

print("\n6. Profit by Customer Segment:")
print(pd.read_sql(query6, engine))


# QUERY 7: Yearly Sales
query7 = """
SELECT Year, ROUND(SUM(Sales), 2) AS Total_Sales
FROM superstore_sales
GROUP BY Year
ORDER BY Year;
"""

print("\n7. Yearly Sales:")
print(pd.read_sql(query7, engine))

print("\nADVANCED SQL ANALYSIS COMPLETED!")
# STEP 53: Profit Margin by Category

query8 = """
SELECT
    Category,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin
FROM superstore_sales
GROUP BY Category
ORDER BY Profit_Margin DESC;
"""

print("\n8. Profit Margin by Category:")
print(pd.read_sql(query8, engine))
# STEP 54: Top 5 Most Profitable States

query9 = """
SELECT
    State,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore_sales
GROUP BY State
ORDER BY Total_Profit DESC
LIMIT 5;
"""

print("\n9. Top 5 Most Profitable States:")
print(pd.read_sql(query9, engine))
# STEP 55: Top 5 Best-Selling Sub-Categories

query10 = """
SELECT
    `Sub-Category`,
    SUM(Quantity) AS Total_Quantity_Sold
FROM superstore_sales
GROUP BY `Sub-Category`
ORDER BY Total_Quantity_Sold DESC
LIMIT 5;
"""

print("\n10. Top 5 Best-Selling Sub-Categories:")
print(pd.read_sql(query10, engine))
# STEP 56: Monthly Sales Analysis

query11 = """
SELECT
    YEAR(`Order Date`) AS Order_Year,
    MONTH(`Order Date`) AS Order_Month,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM superstore_sales
GROUP BY YEAR(`Order Date`), MONTH(`Order Date`)
ORDER BY Order_Year, Order_Month;
"""

print("\n11. Monthly Sales Analysis:")
print(pd.read_sql(query11, engine))
# STEP 57: Monthly Profit Analysis

query12 = """
SELECT
    YEAR(`Order Date`) AS Order_Year,
    MONTH(`Order Date`) AS Order_Month,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore_sales
GROUP BY YEAR(`Order Date`), MONTH(`Order Date`)
ORDER BY Order_Year, Order_Month;
"""

print("\n12. Monthly Profit Analysis:")
print(pd.read_sql(query12, engine))
# STEP 58: Sales and Profit by Region

query13 = """
SELECT
    Region,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore_sales
GROUP BY Region
ORDER BY Total_Sales DESC;
"""

print("\n13. Sales and Profit by Region:")
print(pd.read_sql(query13, engine))
# STEP 59: Sales and Profit by Customer Segment

query14 = """
SELECT
    Segment,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore_sales
GROUP BY Segment
ORDER BY Total_Sales DESC;
"""

print("\n14. Sales and Profit by Customer Segment:")
print(pd.read_sql(query14, engine))
# STEP 60: Average Sales by Category

query15 = """
SELECT
    Category,
    ROUND(AVG(Sales), 2) AS Average_Sales
FROM superstore_sales
GROUP BY Category
ORDER BY Average_Sales DESC;
"""

print("\n15. Average Sales by Category:")
print(pd.read_sql(query15, engine))
# STEP 61: Average Profit by Category

query16 = """
SELECT
    Category,
    ROUND(AVG(Profit), 2) AS Average_Profit
FROM superstore_sales
GROUP BY Category
ORDER BY Average_Profit DESC;
"""

print("\n16. Average Profit by Category:")
print(pd.read_sql(query16, engine))
# STEP 62: Loss-Making States

query17 = """
SELECT
    State,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore_sales
GROUP BY State
HAVING SUM(Profit) < 0
ORDER BY Total_Profit ASC;
"""

print("\n17. Loss-Making States:")
print(pd.read_sql(query17, engine))
# STEP 63: Top 5 States by Quantity Sold

query18 = """
SELECT
    State,
    SUM(Quantity) AS Total_Quantity
FROM superstore_sales
GROUP BY State
ORDER BY Total_Quantity DESC
LIMIT 5;
"""

print("\n18. Top 5 States by Quantity Sold:")
print(pd.read_sql(query18, engine))
# STEP 64: Top 5 States by Average Profit

query19 = """
SELECT
    State,
    ROUND(AVG(Profit), 2) AS Average_Profit
FROM superstore_sales
GROUP BY State
ORDER BY Average_Profit DESC
LIMIT 5;
"""

print("\n19. Top 5 States by Average Profit:")
print(pd.read_sql(query19, engine))
# STEP 65: Profit Margin by Region

query20 = """
SELECT
    Region,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin
FROM superstore_sales
GROUP BY Region
ORDER BY Profit_Margin DESC;
"""

print("\n20. Profit Margin by Region:")
print(pd.read_sql(query20, engine))