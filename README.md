# Business Data Analysis Using Python and SQL

## Project Overview
This project focuses on analyzing business sales data using Python, SQL, and data visualization techniques.

The objective is to understand sales performance, profitability, regional performance, product categories, and business trends to generate meaningful business insights.

## Technologies Used
- Python
- SQL
- MySQL
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SQLAlchemy
- VS Code
- MySQL Workbench

## Dataset Information
The project uses a Superstore Sales dataset containing 9,994 original records.

**Dataset columns:**
- Order Date
- Region
- State
- Category
- Sub-Category
- Segment
- Sales
- Profit
- Quantity

After removing duplicate records, 9,992 records were retained.

## Project Workflow

### 1. Data Cleaning Using Python
- Loaded the dataset using Pandas.
- Checked missing values.
- Identified and removed duplicate records.
- Converted Order Date into datetime format.
- Saved the cleaned dataset as a CSV file.

### 2. Exploratory Data Analysis (EDA)
Analyzed:
- Total sales and profit.
- Sales and profit by category.
- Regional sales and profit.
- Customer segment performance.
- State-wise performance.
- Sub-category performance.
- Yearly sales and profit trends.
- Profit margins.

### 3. Data Visualization
Created 14 visualizations using Matplotlib and Seaborn to understand business performance.

### 4. MySQL Integration
- Created a MySQL database.
- Connected Python with MySQL using SQLAlchemy.
- Imported the cleaned dataset into MySQL.
- Verified the imported records.

### 5. SQL Business Analysis
Performed 20 SQL business queries using:
- SELECT
- WHERE
- GROUP BY
- ORDER BY
- HAVING
- Aggregate functions
- Date functions
- LIMIT

## Key Business Results

| Metric | Result |
|---|---:|
| Total Records | 9,992 |
| Total Sales | 2,296,914.56 |
| Total Profit | 286,408.34 |
| Total Quantity Sold | 37,869 |
| Profit Margin | 12.47% |

## Key Business Insights
1. Technology generated the highest sales and profit among the three categories.
2. The West region generated the highest sales and profit.
3. Tables, Bookcases, and Supplies recorded negative total profit.
4. Consumer customers generated the highest sales and profit among the customer segments.
5. 2017 recorded the highest yearly sales and profit.
6. Copiers was the most profitable sub-category.

## Project Structure

```text
Business_Data_Analysis/
│
├── analysis.py
├── superstore_sales.csv
├── cleaned_superstore.csv
├── README.md
│
└── charts/
    ├── sales_by_category.png
    ├── profit_by_category.png
    ├── sales_by_region.png
    ├── profit_by_region.png
    ├── sales_by_segment.png
    ├── profit_by_segment.png
    ├── top_10_profitable_subcategories.png
    ├── least_10_profitable_subcategories.png
    ├── top_10_states_by_sales.png
    ├── top_10_states_by_profit.png
    ├── sales_by_subcategory.png
    ├── yearly_sales_trend.png
    ├── yearly_profit_trend.png
    └── sales_vs_profit_by_category.png
```

## How to Run the Project

1. Install Python.
2. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn sqlalchemy pymysql
```

3. Install and configure MySQL Server.
4. Create the `business_analytics` database.
5. Place the dataset in the project folder.
6. Run the Python script:

```bash
python analysis.py
```

**Note:** Enter your local MySQL password when prompted. Do not upload or share your database password.

## Conclusion

This project helped demonstrate practical skills in Python programming, SQL querying, data cleaning, exploratory data analysis, data visualization, and business insight generation.

The analysis provides useful information about sales performance and profitability that can support better business decisions.

## Author
Final-Year Computer Science Engineering Student

**Project:** Business Data Analysis Using Python and SQL
