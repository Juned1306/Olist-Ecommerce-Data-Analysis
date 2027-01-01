# E-commerce Sales & Delivery Analysis (Olist) – Project Kit

A weekend-sized data analyst portfolio project using SQL (MySQL), Python (Pandas) and charts.

## What is in this kit

| File | What it does |
|---|---|
| `load_to_mysql.py` | Loads the 8 Olist CSV files into MySQL, with date types and indexes |
| `queries.sql` | 6 MySQL queries: revenue, categories, delivery vs reviews, repeat customers, top sellers, delivery time by state |
| `analysis.py` | Cleans the data in Pandas, answers the same questions, saves charts and every number |
| `findings_template.md` | Your project write-up. You fill it with your own numbers |

## Important: be honest about what is tested

The Python and SQL here were tested on a small made-up dataset with the same columns. They have **not** been run on the real Olist data or against a real MySQL server. Expect to fix a small error or two. That is normal, and fixing them is part of the learning. If something breaks, paste the error to Claude.

## Step 1 – Set up

1. Install Python 3.10+ and MySQL 8+ (with MySQL Workbench).
2. Install the libraries:
   ```
   pip install pandas matplotlib sqlalchemy pymysql
   ```
3. Download the dataset: search Kaggle for **"Brazilian E-Commerce Public Dataset by Olist"** (owner: olistbr, about 100,000 orders from 2016 to 2018). Unzip it and put the CSV files in a folder called `data` next to these scripts.
   The license is CC BY-NC-SA 4.0, which is fine for a portfolio project. Credit Olist as the source in your README.

## Step 2 – Explore first (do not skip)

Before running anything, open two or three CSVs (in Excel or Pandas) and look at the columns. Know what one row means in each table. This is what interviewers check first.

## Step 3 – SQL (MySQL)

1. In MySQL: `CREATE DATABASE olist;`
2. Open `load_to_mysql.py` and put your MySQL password in `DB_URL`.
3. Run `python load_to_mysql.py`.
4. Open `queries.sql` in MySQL Workbench and run the queries **one at a time**. Write down each result.
5. Try changing each query (another month range, another state). If you can't, you don't understand it yet.

## Step 4 – Pandas

1. Run `python analysis.py`.
2. Read `analysis.py` from top to bottom. Every block has a comment saying what it does.
3. Compare the Pandas answers with your SQL answers. They should match. If not, find out why. It makes a great interview story.

## Step 5 – Decisions you must make and explain

- **Partial months:** the first and last months in the data are often incomplete. Decide whether to drop them and say why.
- **"Delivered" definition:** both scripts use `order_status = 'delivered'` with a delivery date present.
- **Revenue definition:** both use the sum of item prices, with freight excluded.
- **Duplicate reviews:** some orders have several reviews. Both scripts keep the latest one.
- **Correlation is not causation:** say "late delivery is associated with lower scores", not "causes".

## Step 6 – Write it up and publish

1. Open `findings_numbers.txt` (created by `analysis.py`) and your SQL results.
2. Fill in `findings_template.md` with your real numbers and your own words. Save it as `README.md` in your GitHub repo.
3. Push everything to a GitHub repo: the scripts, the `charts` folder, and the write-up. Do **not** upload the raw CSVs. Link to Kaggle instead.
4. Send Claude the repo link, the tools you really used, and your 3 to 5 findings with numbers. It will then replace Weatherly on your data analyst resume.

## Optional upgrade

Build a one-page Power BI dashboard from the same tables, but only add Power BI to your resume if you really do it.

## Interview questions to practise

- Why did you pick these five questions?
- What cleaning did you do, and why?
- How did you define revenue and a late delivery?
- What are the limits of this analysis? (One marketplace, 2016 to 2018, no cost data, correlation only.)
- What would you recommend to the business, and what would you analyse next?
