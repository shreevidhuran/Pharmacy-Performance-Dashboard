
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==========================================
# PHARMACY PERFORMANCE DASHBOARD
# ==========================================

st.set_page_config(
    page_title="Pharmacy Performance Dashboard",
    page_icon="💊",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "pharmacy_sales_sample.csv"

st.title("💊 Pharmacy Performance Dashboard")
st.caption("Sales Analytics | Healthcare & Pharmacy")

# ------------------------------------------
# LOAD DATA
# ------------------------------------------

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    numeric_columns = [
        "UnitsSold", "UnitPriceINR", "TotalRevenueINR"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    return df

try:
    df = load_data()
except Exception as error:
    st.error(f"Unable to load dataset: {error}")
    st.stop()

required_columns = [
    "TransactionID", "Date", "DrugName", "Category",
    "UnitsSold", "UnitPriceINR", "TotalRevenueINR",
    "StoreLocation", "GenericStatus"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()

# ------------------------------------------
# DATA VALIDATION
# ------------------------------------------

issues = []

for col in required_columns:
    missing = df[col].isna()

    for idx in df.index[missing]:
        issues.append({
            "Row": idx + 2,
            "Field": col,
            "Issue": "Missing value"
        })

for col in ["UnitsSold", "UnitPriceINR", "TotalRevenueINR"]:
    invalid = df[col].isna() | (df[col] < 0)

    for idx in df.index[invalid]:
        issues.append({
            "Row": idx + 2,
            "Field": col,
            "Issue": "Invalid or negative numeric value"
        })

for idx in df.index[df["Date"].isna()]:
    issues.append({
        "Row": idx + 2,
        "Field": "Date",
        "Issue": "Invalid date"
    })

for idx in df.index[df["TransactionID"].duplicated(keep=False)]:
    issues.append({
        "Row": idx + 2,
        "Field": "TransactionID",
        "Issue": "Duplicate transaction ID"
    })

revenue_check = (
    df["UnitsSold"] * df["UnitPriceINR"]
).round(2)

revenue_mismatch = (
    revenue_check != df["TotalRevenueINR"].round(2)
)

for idx in df.index[revenue_mismatch.fillna(False)]:
    issues.append({
        "Row": idx + 2,
        "Field": "TotalRevenueINR",
        "Issue": "Revenue does not match quantity × unit price"
    })

# Keep only valid records for analysis
invalid_rows = sorted(set(
    issue["Row"] - 2 for issue in issues
))

valid_df = df.drop(index=invalid_rows).copy()

# ------------------------------------------
# SIDEBAR FILTERS
# ------------------------------------------

st.sidebar.header("Dashboard Filters")

categories = st.sidebar.multiselect(
    "Select Category",
    sorted(valid_df["Category"].dropna().unique()),
    default=sorted(valid_df["Category"].dropna().unique())
)

locations = st.sidebar.multiselect(
    "Select Store Location",
    sorted(valid_df["StoreLocation"].dropna().unique()),
    default=sorted(valid_df["StoreLocation"].dropna().unique())
)

brands = st.sidebar.multiselect(
    "Select Product Type",
    sorted(valid_df["GenericStatus"].dropna().unique()),
    default=sorted(valid_df["GenericStatus"].dropna().unique())
)

filtered = valid_df[
    valid_df["Category"].isin(categories)
    & valid_df["StoreLocation"].isin(locations)
    & valid_df["GenericStatus"].isin(brands)
].copy()

# ------------------------------------------
# KPI CALCULATIONS
# ------------------------------------------

revenue = filtered["TotalRevenueINR"].sum()
units = filtered["UnitsSold"].sum()
transactions = filtered["TransactionID"].nunique()
products = filtered["DrugName"].nunique()

st.subheader("Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"₹{revenue:,.2f}")
c2.metric("Units Sold", f"{units:,.0f}")
c3.metric("Transactions", f"{transactions}")
c4.metric("Products", f"{products}")

st.divider()

# ------------------------------------------
# DAILY SALES TREND
# ------------------------------------------

st.subheader("📈 Daily Revenue Trend")

daily = (
    filtered.groupby("Date", as_index=False)
    ["TotalRevenueINR"].sum()
    .sort_values("Date")
)

if len(daily) > 0:
    daily["DailyGrowthPercent"] = (
        daily["TotalRevenueINR"].pct_change() * 100
    )

    fig = px.line(
        daily,
        x="Date",
        y="TotalRevenueINR",
        markers=True,
        title="Daily Revenue (INR)"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Daily growth is calculated against the previous "
        "available date. The first date has no comparison."
    )
else:
    st.info("No records available for selected filters.")

# ------------------------------------------
# PRODUCT PERFORMANCE
# ------------------------------------------

st.divider()
st.subheader("💊 Product Performance")

product_sales = (
    filtered.groupby("DrugName", as_index=False)
    .agg(
        Revenue=("TotalRevenueINR", "sum"),
        Units=("UnitsSold", "sum")
    )
)

if not product_sales.empty:
    product_sales["ContributionPercent"] = (
        product_sales["Revenue"]
        / product_sales["Revenue"].sum() * 100
    )

    fig = px.bar(
        product_sales.sort_values("Revenue", ascending=False),
        x="DrugName",
        y="Revenue",
        color="Revenue",
        title="Revenue by Product",
        labels={"Revenue": "Revenue (INR)"}
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        product_sales.sort_values("Revenue", ascending=False),
        use_container_width=True,
        hide_index=True
    )

# ------------------------------------------
# CATEGORY ANALYSIS
# ------------------------------------------

st.divider()
st.subheader("📊 Category Performance")

category_sales = (
    filtered.groupby("Category", as_index=False)
    ["TotalRevenueINR"].sum()
)

if not category_sales.empty:
    fig = px.pie(
        category_sales,
        names="Category",
        values="TotalRevenueINR",
        hole=0.4,
        title="Revenue Contribution by Category"
    )

    st.plotly_chart(fig, use_container_width=True)

# ------------------------------------------
# BRANDED VS GENERIC
# ------------------------------------------

st.divider()
st.subheader("🏷️ Branded vs Generic Analysis")

brand_sales = (
    filtered.groupby("GenericStatus", as_index=False)
    .agg(
        Revenue=("TotalRevenueINR", "sum"),
        Units=("UnitsSold", "sum"),
        Transactions=("TransactionID", "nunique")
    )
)

if not brand_sales.empty:
    fig = px.bar(
        brand_sales,
        x="GenericStatus",
        y="Revenue",
        color="GenericStatus",
        title="Branded vs Generic Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        brand_sales,
        use_container_width=True,
        hide_index=True
    )

# ------------------------------------------
# STOCK PRIORITIES
# ------------------------------------------

st.divider()
st.subheader("📦 Inventory Opportunities")

st.info(
    "The supplied dataset does not contain stock quantity, "
    "reorder level, or inventory fields. Therefore, actual "
    "low-stock and reorder priorities cannot be calculated. "
    "Use unit sales as a demand indicator only."
)

if not product_sales.empty:
    demand = product_sales.sort_values(
        "Units", ascending=False
    )

    st.write("Products ranked by units sold:")

    st.dataframe(
        demand[["DrugName", "Units", "Revenue"]],
        use_container_width=True,
        hide_index=True
    )

# ------------------------------------------
# MARGIN AND GROWTH LIMITATIONS
# ------------------------------------------

st.divider()
st.subheader("💰 Margin and Growth Analysis")

st.warning(
    "Gross margin cannot be calculated because the supplied "
    "dataset does not contain product cost or cost of goods sold."
)

st.info(
    "Daily revenue growth is available above. A full-period "
    "year-over-year or month-over-month growth rate cannot "
    "be established from this five-day dataset."
)

# ------------------------------------------
# DATA QUALITY REPORT
# ------------------------------------------

st.divider()
st.subheader("🔍 Data Quality Report")

q1, q2, q3 = st.columns(3)

q1.metric("Original Records", len(df))
q2.metric("Valid Records", len(valid_df))
q3.metric("Records With Issues", len(invalid_rows))

if issues:
    st.error("Data quality issues detected.")
    st.dataframe(
        pd.DataFrame(issues),
        use_container_width=True,
        hide_index=True
    )
else:
    st.success("All supplied records passed implemented validation checks.")

# ------------------------------------------
# DOWNLOAD REPORTS
# ------------------------------------------

st.divider()
st.subheader("📥 Download Reports")

col1, col2 = st.columns(2)

with col1:
    st.download_button(
        "Download Filtered Sales CSV",
        filtered.to_csv(index=False),
        "pharmacy_filtered_sales.csv",
        "text/csv"
    )

with col2:
    st.download_button(
        "Download Validation Log",
        pd.DataFrame(
            issues,
            columns=["Row", "Field", "Issue"]
        ).to_csv(index=False),
        "pharmacy_validation_log.csv",
        "text/csv"
    )

st.caption(
    "Educational dashboard using synthetic pharmacy sales data. "
    "Not intended for clinical or financial decision-making."
)
