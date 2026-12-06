"""
ISM2411 Lab 15 - Aggregate & Chart - Capstone Warm-up
Author: Antonio Quiros
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── LOAD ──────────────────────────────────────────────────────
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print(df.columns.tolist())
print(df.head())

# ── EXERCISE 1: Q1 Revenue by region ──────────────────────────
# Business question: Which region brings in the most revenue?
q1 = df.groupby("region")["revenue"].sum().reset_index()
q1 = q1.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(q1["region"], q1["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.close()

top = q1.iloc[0]
print(f"Finding Q1: {top['region']} had the highest revenue at ${top['revenue']:,.0f}.")
# Finding Q1: The South region drove $605,455 in revenue, which is 32.2% of the $1.88M total and 28.6% above the average region ($470,759).

# ── EXERCISE 2: Q2 Monthly revenue trend ──────────────────────
# Business question: Which months are strongest?
df["month"] = df["order_date"].dt.month
q2 = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(9, 5))
plt.plot(q2.index, q2.values, marker="o", color="seagreen")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month (1 = January)")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.close()

peak_month = q2.idxmax()
avg_month = q2.mean()
pct_above = (q2.max() / avg_month - 1) * 100
print(f"Finding Q2: month {peak_month} was the peak at ${q2.max():,.0f}, {pct_above:.1f}% above the monthly average of ${avg_month:,.0f}.")
# Finding Q2: December (month 12) was the peak month at $199,684, which is 26.5% above the monthly average of $157,883.

# ── EXERCISE 3 + 5: Q3 Order size distribution (Seaborn) ──────
# Business question: What does a typical order look like?
# Exercise 5 (Seaborn): this chart uses sns.histplot instead of plt.hist.
plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, color="darkorange")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.close()

med = df["revenue"].median()
mean = df["revenue"].mean()
print(f"Median order: ${med:,.2f}   Mean order: ${mean:,.2f}")
if mean > med * 1.05:
    print("Distribution looks RIGHT-skewed (mean > median).")
elif mean < med * 0.95:
    print("Distribution looks LEFT-skewed (mean < median).")
else:
    print("Distribution looks approximately symmetric.")
# Finding Q3: The median order is $144.99 and the mean is $409.32, so the distribution is right-skewed. A small number of large orders pull the mean up to almost 3 times the median, so an analyst should use the median to describe a typical order and the mean to describe total revenue per order.
# Seaborn difference: The seaborn histogram looked cleaner with its default styling and needed only one line (sns.histplot) instead of setting up the bars manually.

# ── EXERCISE 4: Q4 Your own question ──────────────────────────
# Business question: Which product category earns the most per order?
# Chart choice: a bar chart fits because I am comparing one number (average order) across a handful of product categories.
q4 = df.groupby("product_category")["revenue"].mean().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(q4.index, q4.values, color="mediumpurple")
plt.title("Average Order Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Average Order Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.close()
print(f"Finding Q4: {q4.index[0]} had the highest average order at ${q4.iloc[0]:,.2f}.")
# Finding Q4: Electronics had the highest average order at $1,078.64, about 2.6 times the overall average order of $409.32.

# ── EXERCISE 6: Multiple aggregations ─────────────────────────
summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count"),
)
summary["avg_order_value"] = summary["total_revenue"] / summary["order_count"]
print(summary)
print("Most orders:", summary["order_count"].idxmax())
print("Highest average order value:", summary["avg_order_value"].idxmax())
# Answer: South has the most orders (1,465), but North has the highest average order value ($454.00). South wins on volume, while North wins on spend per order.

print("Lab 15 complete.")

"""
SELF-ASSESSMENT
1. Could a stranger state the key finding of each chart in 10 seconds?
   Yes for Q1 (South is the tallest bar), Q2 (the line peaks in December), and Q4
   (Electronics is the tallest bar). Q3 is harder because the histogram needs a
   sentence about skew, so I would add the median and mean as labels on the chart.

2. Findings as numbers with context:
   Q1: South drove $605,455 in revenue, which is 28.6% above the average region ($470,759).
   Q2: December was the peak month at $199,684, which is 26.5% above the monthly average of $157,883.
   Q3: The median order is $144.99 versus a mean of $409.32, so the data is right-skewed
       and the mean is almost 3 times the median.

3. What felt difficult or unclear in this lab?
   I had trouble understanding how .agg() works. It was confusing that one call could
   calculate both total revenue and order count per region. It made sense once I saw
   the format: new_name=("column", "calculation").
"""