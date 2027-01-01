# E-commerce Sales & Delivery Analysis

> Fill every [BRACKET] with your own real results and your own words. Delete these instructions lines (starting with `>`).

## Goal
Analyse [NUMBER] orders from the Olist Brazilian e-commerce marketplace ([DATE RANGE]) to understand [YOUR MAIN GOAL, for example: what drives revenue and customer satisfaction].

**Data source:** Olist Brazilian E-Commerce Public Dataset (Kaggle, CC BY-NC-SA 4.0).
**Tools:** MySQL, Python (Pandas, Matplotlib), [anything else you truly used].

## Questions I answered
1. How does revenue change month by month?
2. Which product categories earn the most?
3. Are late deliveries associated with lower review scores?
4. What share of customers order more than once?
5. Who are the top sellers in each state?

## Method
- Loaded [NUMBER] tables into MySQL and joined them on [KEYS YOU USED].
- Cleaning: [WHAT YOU DID: missing delivery dates, duplicate reviews, date conversion, partial months].
- Definitions: revenue = [YOUR DEFINITION]; delivered order = [YOUR DEFINITION]; late = [YOUR DEFINITION].
- Repeated the analysis in Pandas and checked that both gave the same results: [YES / WHAT DIFFERED AND WHY].

## Key findings
> Each finding needs a real number from `findings_numbers.txt` or your SQL results.

1. **Revenue:** [FINDING WITH NUMBERS, e.g. trend, peak month, and any months you excluded and why].
2. **Categories:** [TOP CATEGORIES AND THEIR REVENUE SHARE].
3. **Delivery vs reviews:** [AVERAGE SCORE ON TIME VS LATE, AND % OF ORDERS LATE].
4. **Repeat customers:** [% WHO ORDERED MORE THAN ONCE AND WHAT THAT MEANS].
5. **Sellers:** [ANYTHING YOU NOTICED, e.g. concentration in a few states].

## Charts
![Monthly revenue](charts/monthly_revenue.png)
![Top categories](charts/top_categories.png)
![Review score by delay](charts/review_by_delay.png)

## Recommendations
> Base each one on a finding above. Keep them realistic.

1. [RECOMMENDATION] because [FINDING].
2. [RECOMMENDATION] because [FINDING].

## Limitations
- [e.g. one marketplace and a 2-year period]
- [e.g. no cost or profit data, so this is revenue, not profit]
- [e.g. results show association, not cause]

## How to run
```
pip install pandas matplotlib sqlalchemy pymysql
python load_to_mysql.py     # then run queries.sql in MySQL Workbench
python analysis.py
```
