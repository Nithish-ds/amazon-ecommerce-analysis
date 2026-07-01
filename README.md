# E-Commerce Sales Analysis & Power BI Dashboard

## Project Overview

This project analyzes a large-scale E-Commerce dataset containing over 880,000 customer orders. The goal was to clean the data, perform exploratory data analysis (EDA) using Python, and build interactive business dashboards using Power BI.

The project focuses on understanding sales performance, customer behavior, discounts, seller performance, location-based trends, and time-based sales patterns.

---

## Tools & Technologies Used

* Python
* Pandas
* Power BI
* VS Code
* Git & GitHub

---

## Dataset Information

The dataset contains information about:

* Orders
* Products
* Categories & Subcategories
* Brands
* Prices & Discounts
* Customer Ratings & Reviews
* Sellers
* Locations
* Payment Methods
* Devices
* Shipping Information
* Returns

Dataset Size:

* Records: 884,010+
* Features: Multiple business-related columns

---

## Data Cleaning Performed

* Converted purchase dates into datetime format
* Checked missing values
* Checked duplicate records
* Validated product prices
* Validated customer ratings
* Created new business columns:

  * Revenue
  * Discount Amount
  * Month
  * Year
* Removed returned orders for revenue analysis

---

## Analysis Performed

### Sales Analysis

* Revenue by Category
* Revenue by Subcategory
* Sales With Returns
* Sales Without Returns

### Discount Analysis

* Average Discount by Subcategory
* Total Discount Amount by Subcategory

### Brand Analysis

* Revenue by Brand
* Number of Orders by Brand
* Average Revenue per Order
* Average Discount by Brand

### Rating Analysis

* Average Rating by Brand
* Review Count by Brand

### Location Analysis

* Orders by Location
* Average Shipping Time by Location

### Return Analysis

* Return Rate by Brand
* Return Rate by Location

### Date Analysis

* Revenue by Year
* Average Revenue by Year
* Sales by Month
* Average Revenue by Month

### Seller Analysis

* Top Sellers by Revenue
* Top Sellers by Orders
* Seller Rating Distribution
* Seller Rating Statistics

---

## Power BI Dashboard

### Page 1 – Brand Analysis

Features:

* Total Revenue KPI
* Total Orders KPI
* Average Revenue per Order KPI
* Average Discount KPI
* Revenue by Brand
* Revenue by Category
* Average Revenue per Order by Brand
* Discount Analysis Treemap
* Interactive Brand & Category Filters

### Page 2 – Time Analysis

Features:

* Revenue Trend by Month
* Orders by Month
* Revenue by Year
* Average Revenue by Month
* Month & Year Filters

### Page 3 – Operations & Seller Analysis

Features:

* Average Seller Rating
* Average Shipping Time
* Total Sellers
* Orders by Location
* Average Revenue by Location
* Shipping Time by Location
* Top 10 Sellers by Revenue

---

## Key Insights

* Electronics generated the highest share of revenue.
* Revenue distribution across brands was relatively balanced.
* Average order value remained consistent across months.
* Chennai showed the highest average shipping time.
* Seller ratings were generally stable, averaging around 3.75.
* Revenue differences between top brands were minimal, indicating a balanced marketplace.

---

## Project Structure

```text
E-commerce_Project/
│
├── amazon_ecommerce_analysis.py
├── cleaned_data.csv
├── Ecommerce_Dashboard.pbix
├── dashboards/
│   ├── page1_brand_analysis.png
│   ├── page2_time_analysis.png
│   └── page3_operations_analysis.png
└── README.md
```

## Learning Outcomes

Through this project, I gained practical experience in:

* Data Cleaning with Pandas
* Exploratory Data Analysis (EDA)
* Feature Engineering
* Business Analytics
* Dashboard Design
* Power BI Visualization
* GitHub Project Management

---

## Author

**Nithish Kumar**

BCA Data Science Student

Passionate about Data Analytics, Data Science, Python, SQL, and Business Intelligence.
