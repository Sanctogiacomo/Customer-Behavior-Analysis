<div align="center">

# 🛍️ Customer Shopping Behavior Analysis

**3,900 retail transactions, from raw data to dashboard**

![Python](https://img.shields.io/badge/Python-pandas-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-SQL-4169E1?logo=postgresql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811)

![Customer Behavior Dashboard](Dashboard.png)

</div>

---

## 📊 At a glance

| Total revenue | Average purchase | Average rating | Subscribers |
|:---:|:---:|:---:|:---:|
| **$233,081** | **$59.76** | **3.75** | **27%** |

## 🔄 Workflow

`Raw CSV` → `Clean with Python` → `Query in PostgreSQL` → `Visualise in Power BI`

## 🧰 Tools

- **Python (pandas):** data cleaning and feature engineering
- **PostgreSQL:** SQL analysis
- **Power BI:** interactive dashboard

## 📁 Files

| File | Contents |
|---|---|
| `Customer Shopping Behaviour Today.py` | Cleaning and loading into PostgreSQL |
| `Customer_Behaviour_Queries.sql` | Analysis queries |
| `Customer Behavior Dashboard.pbix` | Power BI dashboard |
| `customer_shopping_behavior.csv` | Raw dataset |

## 🧹 Data preparation

- Filled 37 missing review ratings with the median for each product category
- Renamed columns to snake_case
- Created `age_group` (age quartiles) and `purchase_frequency_days`
- Dropped `promo_code_used`, which duplicated `discount_applied`

## 🔍 Key findings

| Category | Revenue |
|---|---:|
| Clothing | $104,264 |
| Accessories | $74,200 |
| Footwear | $36,093 |
| Outerwear | $18,524 |

| Age group | Ages | Revenue |
|---|:---:|---:|
| Young Adults | 18–31 | $62,143 |
| Middle-Aged | 45–57 | $59,197 |
| Adults | 32–44 | $55,978 |
| Senior | 58–70 | $55,763 |

- Men account for more revenue because they made more purchases. Average spend is similar for men and women.
- Gloves (3.86), Sandals (3.84) and Boots (3.82) have the highest average ratings.

## ⚠️ Limitation

> Every subscriber and every discounted purchase in this dataset is male. This may reflect synthetic data or how it was collected, so conclusions about subscriptions and discounts should be treated with caution.

## 💡 Recommendations

1. Check why no female customer has a subscription or discount.
2. A/B test subscription incentives, including offers to women.
3. Test lower discounts on hats and sneakers, using margin data to judge profit.

## ▶️ How to run

1. Install the packages: `pip install pandas sqlalchemy psycopg2-binary`
2. Create a PostgreSQL database and update the connection details in the Python script.
3. Set the `DB_PASSWORD` environment variable.
4. Run the Python script, then the SQL queries.
5. Open the `.pbix` file in Power BI Desktop.

## 👤 Author

James Chukwuka Ohayi
