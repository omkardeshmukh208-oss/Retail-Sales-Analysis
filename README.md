
# Retail Sales Analysis

## Project Overview
This project analyzes retail sales data to identify business trends, evaluate profitability, understand customer purchasing behavior, and generate actionable business insights.

The project uses Python, MySQL, SQL, and Power BI to perform data cleaning, exploratory data analysis, database analysis, and interactive dashboard development.

## Tools and Technologies
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- MySQL
- SQL
- Power BI
- VS Code

## Dataset
- Dataset: Sample Superstore
- Original records: 9,994
- Cleaned records: 9,993
- Columns after cleaning: 20

## Project Workflow
1. Collected and inspected the retail sales dataset.
2. Cleaned the data using Python and Pandas.
3. Performed exploratory data analysis (EDA).
4. Created visualizations to identify sales and profit trends.
5. Imported cleaned data into MySQL.
6. Executed SQL queries for business analysis.
7. Developed interactive Power BI dashboards.

## Key Business Insights
- Total Sales: $2,296,919.49
- Total Profit: $286,409.08
- Total Orders: 5,009
- Total Customers: 793
- Overall Profit Margin: 12.47%
- West region generated the highest sales.
- Technology generated the highest category profit.
- Furniture had comparatively low profitability.
- Tables was the largest loss-making sub-category.

## Power BI Dashboards

![Retail Sales Power BI Dashboard](images/dashboard.png)

### Page 1: Retail Sales Analysis
- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Monthly Sales Trend
- Sales by Category
- Regional Sales Performance
- Profit by Sub-Category
- Sales by Customer Segment

### Page 2: Detailed Analysis
- Top 10 Products by Sales
- Profit by Category
- Sales by Ship Mode
- Top 10 Customers by Sales

## Project Structure
```text
Retail-Sales-Analysis/
├── dataset/
├── python/
├── sql/
├── powerbi/
├── images/
├── README.md
├── requirements.txt
├── .env
└── .gitignore
```

## How to Run

1. Clone or download this repository.
2. Install the required Python libraries:

   ```bash
   pip install -r requirements.txt
   ```

3. Configure your MySQL credentials in a local `.env` file.
4. Create the `retail_sales` database and `sales` table in MySQL.
5. Run the Python scripts:

   ```bash
   python python/data_cleaning.py
   python python/eda_analysis.py
   python python/import_to_mysql.py
   ```

6. Execute the SQL queries from `sql/sales_analysis.sql`.
7. Open the Power BI dashboard from the `powerbi` folder.

## Author

**Omkar Anant Deshmukh**

- GitHub: [omkardeshmukh208-oss](https://github.com/omkardeshmukh208-oss)
- LinkedIn: [Omkar Deshmukh](https://www.linkedin.com/in/omkar-deshmukh-b4381131b/)
- Email: omkardeshmukh208@gmail.com
