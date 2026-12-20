import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)
os.makedirs("images", exist_ok=True)

rng = np.random.default_rng(42)
n_rows = 5000

categories = ["Electronics", "Fashion", "Home & Living", "Beauty & Care", "Sports"]
cat_probs = [0.28, 0.27, 0.20, 0.15, 0.10]
price_ranges = {
    "Electronics": (45, 420),
    "Fashion": (15, 110),
    "Home & Living": (20, 180),
    "Beauty & Care": (10, 75),
    "Sports": (25, 160),
}
regions = ["Phnom Penh", "Siem Reap", "Battambang", "Sihanoukville", "Kampong Cham"]
region_probs = [0.48, 0.20, 0.14, 0.10, 0.08]
payments = ["ABA Pay", "Cash on Delivery", "Credit/Debit Card", "Wing"]
pay_probs = [0.42, 0.31, 0.17, 0.10]

# Seasonal weights across 12 months in 2025 (Q4 peak)
month_weights = np.array([0.068, 0.064, 0.072, 0.078, 0.076, 0.075, 0.079, 0.082, 0.086, 0.094, 0.112, 0.114])
month_weights = month_weights / month_weights.sum()

months = rng.choice(np.arange(1, 13), size=n_rows, p=month_weights)
days = np.array([rng.integers(1, 29) for _ in months])
dates = pd.to_datetime({"year": 2025, "month": months, "day": days})

chosen_cats = rng.choice(categories, size=n_rows, p=cat_probs)
unit_prices = np.round([rng.uniform(*price_ranges[c]) for c in chosen_cats], 2)
quantities = rng.choice([1, 2, 3, 4], size=n_rows, p=[0.62, 0.24, 0.10, 0.04])
chosen_regions = rng.choice(regions, size=n_rows, p=region_probs)
chosen_payments = rng.choice(payments, size=n_rows, p=pay_probs)
ratings = np.round(np.clip(rng.normal(4.3, 0.5, size=n_rows), 1.0, 5.0), 1)
customer_ages = rng.integers(18, 56, size=n_rows)

df_raw = pd.DataFrame({
    "Order_ID": [f"ORD-{10001 + i}" for i in range(n_rows)],
    "Order_Date": dates.dt.strftime("%Y-%m-%d"),
    "Category": chosen_cats,
    "Unit_Price": unit_prices,
    "Quantity": quantities,
    "Customer_Age": customer_ages.astype(float),
    "Region": chosen_regions,
    "Payment_Method": chosen_payments,
    "Rating": ratings,
})

# Inject realistic messy data into raw file for cleaning demonstration
messy_idx_age = rng.choice(n_rows, size=45, replace=False)
df_raw.loc[messy_idx_age, "Customer_Age"] = np.nan
messy_idx_cat = rng.choice(n_rows, size=30, replace=False)
df_raw.loc[messy_idx_cat[:15], "Category"] = df_raw.loc[messy_idx_cat[:15], "Category"].str.lower()
df_raw.loc[messy_idx_cat[15:], "Category"] = " " + df_raw.loc[messy_idx_cat[15:], "Category"] + " "
df_raw = pd.concat([df_raw, df_raw.iloc[:25]], ignore_index=True)

df_raw.to_csv("data/raw/ecommerce_sales_raw.csv", index=False)

# Clean data (matching README code)
df = df_raw.copy()
for col in ["Category", "Region", "Payment_Method"]:
    df[col] = df[col].str.strip().str.title()
df["Payment_Method"] = df["Payment_Method"].replace({"Aba Pay": "ABA Pay"})
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df = df.drop_duplicates()
df = df[(df["Unit_Price"] > 0) & (df["Quantity"] > 0)]
df["Customer_Age"] = df["Customer_Age"].fillna(df["Customer_Age"].median())
df["Revenue"] = (df["Unit_Price"] * df["Quantity"]).round(2)
df["Month"] = df["Order_Date"].dt.month
df["Month_Name"] = df["Order_Date"].dt.strftime("%b")
df.to_csv("data/processed/ecommerce_sales_clean.csv", index=False)

# Print verified metrics
total_orders = len(df)
total_units = int(df["Quantity"].sum())
total_revenue = df["Revenue"].sum()
avg_order_value = df["Revenue"].mean()

cat_rev = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
cat_units = df.groupby("Category")["Quantity"].sum().sort_values(ascending=False)
top_cat_rev = cat_rev.index[0]
top_cat_rev_val = cat_rev.iloc[0]
top_cat_rev_pct = top_cat_rev_val / total_revenue * 100

top_cat_units = cat_units.index[0]
top_cat_units_val = int(cat_units.iloc[0])
top_cat_units_pct = top_cat_units_val / total_units * 100

reg_rev = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
top_reg = reg_rev.index[0]
top_reg_pct = reg_rev.iloc[0] / total_revenue * 100

pay_counts = df["Payment_Method"].value_counts()
top_pay = pay_counts.index[0]
top_pay_pct = pay_counts.iloc[0] / total_orders * 100

monthly_rev = df.groupby("Month")["Revenue"].sum()
peak_month_num = int(monthly_rev.idxmax())
peak_month_name = pd.Timestamp(year=2025, month=peak_month_num, day=1).strftime("%B")
peak_month_rev = monthly_rev.max()
monthly_avg_rev = monthly_rev.mean()
peak_above_avg_pct = (peak_month_rev - monthly_avg_rev) / monthly_avg_rev * 100

print(f"Raw rows: {len(df_raw)}, Clean rows: {total_orders}")
print(f"Total units: {total_units:,}, Total revenue: ${total_revenue:,.2f}, AOV: ${avg_order_value:,.2f}")
print(f"Top cat by revenue: {top_cat_rev} (${top_cat_rev_val:,.2f}, {top_cat_rev_pct:.1f}%)")
print(f"Top cat by units: {top_cat_units} ({top_cat_units_val:,} units, {top_cat_units_pct:.1f}%)")
print(f"Top region: {top_reg} ({top_reg_pct:.1f}% of revenue)")
print(f"Top payment: {top_pay} ({top_pay_pct:.1f}% of orders)")
print(f"Peak month: {peak_month_name} (${peak_month_rev:,.2f}, {peak_above_avg_pct:.1f}% above monthly avg ${monthly_avg_rev:,.2f})")

plt.rcParams["font.family"] = "Segoe UI"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.8

# Chart 1: Revenue by Category
fig, ax = plt.subplots(figsize=(8.5, 4.6), dpi=160)
colors = ["#2563EB" if i == 0 else "#64748B" for i in range(len(cat_rev))]
bars = ax.barh(cat_rev.index[::-1], cat_rev.values[::-1], color=colors[::-1], height=0.58)
ax.set_title("Total Revenue by Product Category (2025)", fontsize=13, fontweight="bold", pad=12, color="#0F172A")
ax.set_xlabel("Total Revenue (USD)", fontsize=10, color="#334155")
ax.xaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
ax.grid(axis="x", linestyle="--", alpha=0.45, color="#CBD5E1")
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
for bar in bars:
    w = bar.get_width()
    ax.text(w + total_revenue * 0.008, bar.get_y() + bar.get_height() / 2,
            f"${w:,.0f}", va="center", ha="left", fontsize=9, fontweight="bold", color="#1E293B")
ax.set_xlim(0, cat_rev.max() * 1.16)
plt.tight_layout()
plt.savefig("images/revenue_by_category.png", dpi=160)
plt.close(fig)

# Chart 2: Monthly Revenue Trend
fig, ax = plt.subplots(figsize=(8.5, 4.5), dpi=160)
month_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
ax.plot(month_labels, monthly_rev.values, marker="o", linewidth=2.5, markersize=7, color="#0D9488")
ax.fill_between(month_labels, monthly_rev.values, color="#0D9488", alpha=0.10)
ax.axhline(monthly_avg_rev, color="#EF4444", linestyle="--", linewidth=1.3, label=f"Monthly Avg (${monthly_avg_rev:,.0f})")
ax.set_title("Monthly Sales Revenue Trend (Jan – Dec 2025)", fontsize=13, fontweight="bold", pad=12, color="#0F172A")
ax.set_ylabel("Revenue (USD)", fontsize=10, color="#334155")
ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
ax.grid(True, linestyle="--", alpha=0.45, color="#CBD5E1")
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#E2E8F0")
plt.tight_layout()
plt.savefig("images/monthly_revenue_trend.png", dpi=160)
plt.close(fig)

# Chart 3: Payment Method Share & Regional Revenue (2 subplots)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 4.3), dpi=160)

pay_pct = (pay_counts / total_orders * 100)
p_colors = ["#2563EB", "#10B981", "#F59E0B", "#8B5CF6"]
wedges, texts, autotexts = ax1.pie(
    pay_pct.values,
    labels=pay_pct.index,
    autopct="%1.1f%%",
    startangle=140,
    colors=p_colors,
    wedgeprops={"width": 0.45, "edgecolor": "white", "linewidth": 2},
    textprops={"fontsize": 8.8, "color": "#1E293B"},
)
for at in autotexts:
    at.set_fontweight("bold")
    at.set_color("#0F172A")
ax1.set_title("Orders by Payment Method", fontsize=11.5, fontweight="bold", color="#0F172A", pad=10)

reg_pct = (reg_rev / total_revenue * 100)
rbars = ax2.barh(reg_pct.index[::-1], reg_pct.values[::-1], color="#3B82F6", height=0.55)
ax2.set_title("Revenue Share by Region", fontsize=11.5, fontweight="bold", color="#0F172A", pad=10)
ax2.set_xlabel("Share of Total Revenue (%)", fontsize=9.5, color="#334155")
ax2.grid(axis="x", linestyle="--", alpha=0.45, color="#CBD5E1")
ax2.set_axisbelow(True)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
for bar in rbars:
    w = bar.get_width()
    ax2.text(w + 1.0, bar.get_y() + bar.get_height() / 2,
             f"{w:.1f}%", va="center", ha="left", fontsize=8.8, fontweight="bold", color="#1E293B")
ax2.set_xlim(0, reg_pct.max() * 1.2)

plt.tight_layout()
plt.savefig("images/payment_and_region_breakdown.png", dpi=160)
plt.close(fig)
print("Charts generated successfully.")
