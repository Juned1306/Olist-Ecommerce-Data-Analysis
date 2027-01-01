# 🛒 E-Commerce Sales & Delivery Analysis

## 🎯 Goal

Analyze **99,441 orders** from the Olist Brazilian e-commerce
marketplace between **September 2016 and October 2018** to
understand revenue trends, product performance, delivery
efficiency, customer satisfaction, and repeat purchasing behavior.

**Data Source:** Olist Brazilian E-Commerce Public Dataset
(Kaggle, CC BY-NC-SA 4.0)

**Dataset:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

**Tools:** Python, Pandas, Matplotlib, SQL, MySQL, Git, GitHub

---

## 📌 Questions I Answered

1. How does revenue change month by month?
2. Which product categories generate the highest revenue?
3. Are late deliveries associated with lower customer review scores?
4. What percentage of customers order more than once?
5. Who are the top-performing sellers across Brazilian states?

---

## 🛠️ Methodology

### Data Processing

Analyzed seven CSV datasets containing:

- Orders
- Customers
- Order items
- Reviews
- Products
- Sellers
- Product category translations

The datasets were combined using common identifiers,
including `order_id`, `customer_id`, `product_id`, and `seller_id`.

### Data Cleaning

- Identified missing values in order records.
- Filtered delivered orders with valid delivery dates.
- Removed duplicate reviews, keeping the latest review per order.
- Converted order timestamps into datetime format.
- Created additional columns for delivery duration,
  delivery delays, and purchase month.
- Identified partial months that could affect revenue trends.

### Business Definitions

**Revenue:** Sum of product prices, excluding freight charges.

**Delivered Order:** An order marked as delivered with
a valid customer delivery date.

**Late Delivery:** An order delivered after its
estimated delivery date.

**Repeat Customer:** A customer who placed two or
more delivered orders.

---

## 📊 Key Findings

### 1. Monthly Revenue Analysis

- Analyzed **99,441 orders**.
- Identified **96,470 delivered orders** with valid delivery dates.
- November 2017 recorded the highest monthly revenue
  of **R$987,648.07**.
- Revenue increased significantly throughout 2017.
- September and December 2016 contained very few delivered
  orders and should be interpreted cautiously.

**Business Insight:**

The monthly revenue analysis highlights periods of
higher sales activity and provides a basis for
monitoring marketplace performance.

### 2. Top Product Categories

The three highest-revenue product categories were:

| Product Category | Revenue |
|---|---:|
| Health & Beauty | R$1,233,131.72 |
| Watches & Gifts | R$1,165,898.98 |
| Bed, Bath & Table | R$1,023,434.76 |

**Business Insight:**

Health & Beauty generated the highest revenue,
followed by Watches & Gifts and Bed, Bath & Table.

These categories represent important contributors
to marketplace sales.

### 3. Delivery Delays vs Customer Reviews

Analyzed **95,824 orders** containing both
delivery information and customer reviews.

| Delivery Status | Orders | Average Rating |
|---|---:|---:|
| On Time / Early | 88,163 | 4.29/5 |
| Late | 7,661 | 2.57/5 |

**Key Observations:**

- **8.0%** of reviewed delivered orders arrived late.
- On-time deliveries received an average rating of **4.29**.
- Late deliveries received an average rating of **2.57**.
- Deliveries delayed by more than seven days
  received an average rating of **1.73**.
- Correlation between delivery duration and review score:
  **-0.334**.

**Business Insight:**

Longer delivery times were associated with
lower customer satisfaction.

However, correlation does not establish causation.

### 4. Repeat Customer Analysis

- Unique customers with delivered orders: **93,350**
- Customers with two or more delivered orders: **2,801**
- Repeat customer percentage: **3.00%**

**Business Insight:**

Only 3% of customers placed multiple delivered orders
within the observed dataset.

This suggests an opportunity to investigate
customer retention and repeat purchasing behavior.

### 5. Seller Performance Analysis

Identified the leading sellers within the five
highest-revenue seller states.

| State | Highest Individual Seller Revenue |
|---|---:|
| São Paulo (SP) | R$226,987.93 |
| Rio de Janeiro (RJ) | R$122,811.38 |
| Minas Gerais (MG) | R$99,309.23 |
| Paraná (PR) | R$72,926.72 |
| Santa Catarina (SC) | R$58,991.80 |

**Business Insight:**

The leading seller in São Paulo generated the
highest individual seller revenue among
the five states examined.

---

## 📈 Charts

### 1. Monthly Revenue

![Monthly Revenue](charts/monthly_revenue.png)

### 2. Top Product Categories

![Top Product Categories](charts/top_categories.png)

### 3. Delivery Delay vs Customer Ratings

![Delivery Delay vs Reviews](charts/review_by_delay.png)

---

## 💡 Business Recommendations

### 1. Improve Delivery Reliability

Late deliveries received an average rating of
**2.57**, compared with **4.29** for on-time deliveries.

**Recommendation:**

Improve shipment tracking, monitor delayed orders,
and prioritize deliveries at risk of missing
their estimated delivery dates.

### 2. Focus on High-Revenue Product Categories

Health & Beauty generated the highest category
revenue of **R$1.23 million**.

**Recommendation:**

Use category-level revenue analysis to guide
inventory planning and marketing strategies.

### 3. Investigate Customer Retention

Only **3.00%** of customers placed multiple
delivered orders.

**Recommendation:**

Investigate repeat purchasing behavior and
evaluate customer loyalty programs and
personalized offers.

---

## ⚠️ Limitations

- The analysis uses historical data from one
  Brazilian e-commerce marketplace.
- Revenue excludes freight charges and does
  not represent profit.
- The analysis focuses primarily on delivered orders.
- Some months contain limited or partial data.
- Delivery delays and customer ratings show an
  association, not a proven causal relationship.

---

## 🚀 How to Run

### Step 1: Clone the Repository

git clone pen the Project

cd Olist-Ecommerce-Data-Analysis

### Step 3: Install Dependencies

pip install pandas matplotlib

### Step 4: Download the Dataset

Download the Brazilian E-Commerce Public Dataset
from Kaggle:

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Extract the required CSV files into the same
directory as `analysis.py`.

### Step 5: Run the Analysis

python analysis.py

### Optional: MySQL Analysis

For the separate MySQL workflow, install:

pip install sqlalchemy pymysql

Configure the database connection in
`load_to_mysql.py`, then run:

python load_to_mysql.py

Execute `queries.sql` using MySQL Workbench.

---

## 📁 Generated Files

The Python analysis generates:

- `charts/monthly_revenue.png`
- `charts/top_categories.png`
- `charts/review_by_delay.png`
- `findings_numbers.txt`

---

## 👨‍💻 Author

**Juned Shaikh**

GitHub: https://github.com/Juned1306

Project Repository:
https://github.com/Juned1306/Olist-Ecommerce-Data-Analysis