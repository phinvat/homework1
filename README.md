# 🛒 Online Shopping Sales Analysis

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C)
![Status](https://img.shields.io/badge/Status-Completed-2EA44F)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

An exploratory data analysis (EDA) project examining **5,000 online retail orders** across product categories, Cambodian regions, payment methods, and monthly timelines in 2025. The goal is to transform raw transaction logs into clear, data-driven business recommendations for inventory planning, regional marketing, and checkout optimization.

> **Key Takeaway:** **Electronics** drives **55.9%** of total revenue (`$529,422.16`), **Phnom Penh** accounts for **48.8%** of sales, **ABA Pay** leads checkout methods (**41.6%**), and **November** is the strongest month (**45.2%** above the monthly average).

---

## 🔗 Demo Link

| Resource | Link |
| --- | --- |
| Cleaned Dataset | [ecommerce_sales_clean.csv](data/processed/ecommerce_sales_clean.csv) |
| Chart Generator Script | [generate_charts.py](generate_charts.py) |
| Revenue by Category Chart | [revenue_by_category.png](images/revenue_by_category.png) |
| Monthly Revenue Trend Chart | [monthly_revenue_trend.png](images/monthly_revenue_trend.png) |

---

## 📑 Table of Contents

1. [Business Understanding](#business-understanding)
2. [Data Understanding](#data-understanding)
3. [Screenshots of Visualizations/Results](#screenshots-of-visualizationsresults)
4. [Technologies](#technologies)
5. [Setup](#setup)
6. [Approach](#approach)
7. [Status](#status)
8. [Credits](#credits)

---

## Business Understanding

### Background & Problem
An online retail store selling across five major product categories in Cambodia needs a clearer picture of customer purchasing behavior. Without structured analysis, decisions about which inventory to restock, which provinces to target with ads, and which payment channels to prioritize rely on guesswork rather than evidence.

### Business Questions
| # | Business Question | Metric Used |
| --- | --- | --- |
| 1 | Which product category generates the highest revenue and unit volume? | Total `Revenue` and `Quantity` by `Category` |
| 2 | How do sales change across the 12 months of the year? | Monthly `Revenue` vs. annual monthly average |
| 3 | Which regions contribute the largest share of revenue? | `Revenue` share (%) by `Region` |
| 4 | Which payment methods do customers prefer most at checkout? | Order share (%) by `Payment_Method` |

### Objectives
- Identify top-performing product categories and high-demand regions.
- Uncover seasonal peaks to guide inventory restocking and holiday promotions.
- Provide practical, evidence-based recommendations to grow total revenue and improve customer checkout experience.

---

## Data Understanding

### Data Summary
| Item | Detail |
| --- | --- |
| Raw Dataset | `data/raw/ecommerce_sales_raw.csv` (5,025 rows before cleaning) |
| Cleaned Dataset | `data/processed/ecommerce_sales_clean.csv` (**5,000** valid orders) |
| Total Units Sold | **7,903** units |
| Total Revenue | **$947,819.66** (Average Order Value: **$189.56**) |
| Time Period | January 2025 – December 2025 |

### Data Dictionary
| Column | Description | Type |
| --- | --- | --- |
| `Order_ID` | Unique transaction identifier | String |
| `Order_Date` | Date the order was placed | Date |
| `Category` | Product category (`Electronics`, `Fashion`, `Home & Living`, `Beauty & Care`, `Sports`) | String |
| `Unit_Price` | Price per item in USD | Float |
| `Quantity` | Number of units purchased in the order | Integer |
| `Customer_Age` | Age of the customer in years | Float |
| `Region` | Delivery province/city (`Phnom Penh`, `Siem Reap`, `Battambang`, `Sihanoukville`, `Kampong Cham`) | String |
| `Payment_Method` | Payment option used (`ABA Pay`, `Cash On Delivery`, `Credit/Debit Card`, `Wing`) | String |
| `Rating` | Customer product rating (1.0 – 5.0) | Float |
| `Revenue` | Engineered metric (`Unit_Price * Quantity`) | Float |

### Data Quality Issues Found & Cleaned
- **Duplicate records:** 25 duplicate order rows were identified and removed.
- **Missing values:** 45 missing `Customer_Age` entries were imputed with the median age.
- **Inconsistent formatting:** Extra whitespace and lowercase category labels (e.g., `" electronics "`) were standardized, and `"Aba Pay"` was normalized to `"ABA Pay"`.
- **Date parsing:** `Order_Date` strings were converted to `datetime` to enable monthly trend aggregation.

---

## Screenshots of Visualizations/Results

### Key Findings Summary
| Metric | Result |
| --- | --- |
| Top Category (Revenue) | **Electronics** — **$529,422.16** (**55.9%** of total revenue) |
| Top Category (Units) | **Electronics** — **2,243 units** (**28.4%** of units sold) |
| Top Region | **Phnom Penh** — **48.8%** of total revenue |
| Top Payment Method | **ABA Pay** — **41.6%** of all orders |
| Peak Sales Month | **November** — **$114,674.40** (**45.2%** above monthly avg of **$78,984.97**) |

### 1. Total Revenue by Product Category
![Total Revenue by Product Category](images/revenue_by_category.png)
- **Insight:** **Electronics** leads all categories by a wide margin ($529,422), followed by **Home & Living** ($162,116) and **Fashion** ($133,369).

### 2. Monthly Sales Revenue Trend
![Monthly Sales Revenue Trend](images/monthly_revenue_trend.png)
- **Insight:** Sales remain steady from January to June, rise above average in July, and surge sharply in **November ($114,674)** and **December**, highlighting strong Q4 year-end demand.

### 3. Payment Method & Regional Breakdown
![Payment Method and Regional Breakdown](images/payment_and_region_breakdown.png)
- **Insight:** Digital payments (**ABA Pay** at **41.6%**) surpass **Cash On Delivery** (**31.9%**), while **Phnom Penh** (**48.8%**) and **Siem Reap** (**18.6%**) generate over two-thirds of total revenue.

### Recommendations
1. **Expand Q4 Electronics Stock:** Increase inventory for high-demand Electronics items ahead of October–December to capture peak year-end sales.
2. **Optimize Digital Checkout:** Feature **ABA Pay** promotions or instant cashback offers, as it already drives over 41% of orders.
3. **Grow Regional Reach:** Maintain fast same-day delivery in **Phnom Penh**, while running targeted shipping discounts in **Siem Reap** and **Battambang** to grow provincial orders.

---

## Technologies

| Technology | Purpose |
| --- | --- |
| **Python 3.13** | Core programming language for data processing and scripting |
| **Pandas & NumPy** | Data cleaning, deduplication, feature engineering, and aggregation |
| **Matplotlib** | Creating bar, line, and donut visualizations |
| **Git & GitHub** | Version control, project documentation, and repository hosting |

---

## Setup

### Prerequisites
- Python 3.10 or higher
- Git

### Installation & Run
```bash
# 1. Clone the repository
git clone https://github.com/phinvat/homework1.git
cd homework1

# 2. Install required Python libraries
pip install -r requirements.txt

# 3. Run the script to clean data and regenerate all charts
python generate_charts.py
```

### Project Structure
```text
homework1/
├── data/
│   ├── raw/
│   │   └── ecommerce_sales_raw.csv
│   └── processed/
│       └── ecommerce_sales_clean.csv
├── images/
│   ├── revenue_by_category.png
│   ├── monthly_revenue_trend.png
│   └── payment_and_region_breakdown.png
├── generate_charts.py
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Approach

This project follows the course's six-step **Data Analysis Lifecycle**:

| Step | Lifecycle Stage | Actions Taken in This Project |
| --- | --- | --- |
| 1 | **Ask Question** | Defined 4 core business questions covering categories, monthly trends, regions, and payment methods |
| 2 | **Get Data** | Loaded raw e-commerce transaction data (`5,025` rows, `9` features) for 2025 |
| 3 | **Investigate Data** | Checked data types, missing `Customer_Age` records, duplicate `Order_ID` rows, and inconsistent category casing |
| 4 | **Prepare Data** | Removed 25 duplicates, imputed missing ages, standardized text labels, and engineered `Revenue` and `Month` |
| 5 | **Analyze Data** | Aggregated revenue, unit volume, regional shares, and monthly averages using Pandas |
| 6 | **Present Results** | Exported clear charts, documented key insights in this `README.md`, and provided actionable recommendations |

---

## Status

**Project Status:** ✅ Completed (`v1.0` — December 2026)

- [x] Define business questions and objectives
- [x] Inspect and clean raw dataset (`5,000` verified orders)
- [x] Generate visualizations and save chart images
- [x] Complete structured `README.md` documentation

---

## Credits

### Author
- **Name:** Phin Vat
- **Student ID:** `0015246`
- **GitHub:** [@phinvat](https://github.com/phinvat)

### Acknowledgements
- Course Instructor (**Ya Yu Eol**) for the 1.3.5 README template and Data Analysis Lifecycle framework
- Python, Pandas, and Matplotlib open-source documentation
