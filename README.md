# 🛒 Olist E-Commerce Sales & Delivery Analysis

## 📌 Project Overview

This project analyzes real-world Brazilian e-commerce data
from Olist to identify sales trends, customer purchasing
behavior, delivery performance, and seller performance.

Using Python, Pandas, Matplotlib, and SQL, the project
transforms raw transactional data into meaningful
business insights.

## 🎯 Project Objectives

The main objectives are:

1. Analyze monthly sales revenue.
2. Identify top-performing product categories.
3. Understand the relationship between delivery delays
   and customer satisfaction.
4. Analyze repeat customer purchasing behavior.
5. Identify top-performing sellers across Brazilian states.

## 🛠️ Technologies Used

- Python
- Pandas
- Matplotlib
- SQL
- MySQL
- Git & GitHub
- Visual Studio Code

## 📊 Dataset

Dataset: Brazilian E-Commerce Public Dataset by Olist

Source:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset contains information about:

- Customers
- Orders
- Order items
- Products
- Sellers
- Payments
- Reviews
- Delivery timestamps
- Geographical locations

## 🔍 Data Analysis Performed

### 1. Monthly Revenue Analysis

Calculated monthly revenue from delivered orders.

Revenue is calculated using product prices,
excluding freight charges.

### 2. Product Category Analysis

Identified the top 10 product categories
based on total revenue.

### 3. Delivery Performance Analysis

Calculated:

- Actual delivery duration
- Delivery delays
- Percentage of late deliveries
- Average review scores by delivery delay

### 4. Repeat Customer Analysis

Identified customers who placed multiple orders
using customer_unique_id.

### 5. Seller Performance Analysis

Identified the top three sellers in each of
the five highest-revenue seller states.

## 📈 Data Visualizations

### Monthly Revenue

charts/monthly_revenue.png

### Top Product Categories

charts/top_categories.png

### Delivery Delay vs Customer Ratings

charts/review_by_delay.png

## 🧹 Data Cleaning

The project includes:

- Missing-value analysis
- Filtering delivered orders
- Removing duplicate reviews
- Converting timestamps into datetime values
- Creating delivery duration and delay features
- Merging multiple datasets

## 📂 Project Structure

Olist-Ecommerce-Data-Analysis/
│
├── analysis.py
├── load_to_mysql.py
├── queries.sql
├── README.md
├── findings_numbers.txt
│
└── charts/
    ├── monthly_revenue.png
    ├── top_categories.png
    └── review_by_delay.png

## 🚀 How to Run

### Step 1: Clone the repository

git clone https://github.com/Juned1306/Olist-Ecommerce-Data-Analysis.git

### Step 2: Open the project

cd Olist-Ecommerce-Data-Analysis

### Step 3: Install dependencies

pip install pandas matplotlib

### Step 4: Download the dataset

Download the Olist dataset from Kaggle.

Extract the CSV files into the same directory
as analysis.py.

### Step 5: Run the analysis

python analysis.py

## 📁 Generated Outputs

The program generates:

- charts/monthly_revenue.png
- charts/top_categories.png
- charts/review_by_delay.png
- findings_numbers.txt

## 💡 Business Applications

This analysis can help an e-commerce company:

- Monitor revenue performance
- Identify high-performing product categories
- Understand customer satisfaction
- Evaluate delivery efficiency
- Measure repeat purchasing behavior
- Identify top-performing sellers

## 👨‍💻 Author

Juned Shaikh

GitHub:
https://github.com/Juned1306
