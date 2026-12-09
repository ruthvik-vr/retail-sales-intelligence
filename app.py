from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="Retail Sales Intelligence",
    page_icon="📊",
    layout="wide"
)

DATA_DIR = Path(__file__).parent / "dashboard_data"

st.title("📊 Enterprise Retail Sales Intelligence")
st.caption(
    "Interactive analysis of the UCI Online Retail dataset | "
    "Historical transaction data: December 2010 – December 2011"
)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
@st.cache_data
def load_data():
    sales = pd.read_csv(DATA_DIR / "retail_cleaned.csv.gz")
    returns = pd.read_csv(DATA_DIR / "retail_returns.csv.gz")
    cancellations = pd.read_csv(DATA_DIR / "retail_cancellations.csv.gz")

    for df in [sales, returns, cancellations]:
        if "InvoiceDate" in df.columns:
            df["InvoiceDate"] = pd.to_datetime(
                df["InvoiceDate"], errors="coerce"
            )

    for df in [sales, returns, cancellations]:
        if "Country" in df.columns:
            df["Country"] = df["Country"].fillna("Unknown")

    return sales, returns, cancellations


try:
    sales_df, returns_df, cancellations_df = load_data()
except Exception as e:
    st.error(f"Could not load dashboard data: {e}")
    st.info(
        "Check that the dashboard_data folder and all three compressed "
        "CSV files are uploaded to the GitHub repository."
    )
    st.stop()


# --------------------------------------------------
# VALIDATE REQUIRED COLUMNS
# --------------------------------------------------
required_columns = [
    "InvoiceDate", "InvoiceNo", "CustomerID",
    "Country", "StockCode", "Description",
    "Quantity", "UnitPrice", "LineValue"
]

missing_columns = [
    col for col in required_columns if col not in sales_df.columns
]

if missing_columns:
    st.error(f"Missing columns in retail_cleaned.csv.gz: {missing_columns}")
    st.stop()

sales_df = sales_df.dropna(subset=["InvoiceDate"]).copy()
sales_df["LineValue"] = pd.to_numeric(
    sales_df["LineValue"], errors="coerce"
).fillna(0)

sales_df["Quantity"] = pd.to_numeric(
    sales_df["Quantity"], errors="coerce"
).fillna(0)

sales_df["CustomerID"] = sales_df["CustomerID"].astype("string")

min_date = sales_df["InvoiceDate"].min().date()
max_date = sales_df["InvoiceDate"].max().date()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------
st.sidebar.header("Dashboard Filters")

selected_dates = st.sidebar.date_input(
    "Select date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

countries = sorted(sales_df["Country"].dropna().unique().tolist())

selected_countries = st.sidebar.multiselect(
    "Select countries",
    options=countries,
    default=["United Kingdom"] if "United Kingdom" in countries else countries
)

if len(selected_dates) != 2:
    st.warning("Please select both a start date and an end date.")
    st.stop()

start_date, end_date = selected_dates

if start_date > end_date:
    st.error("Start date must be before end date.")
    st.stop()

filtered_sales = sales_df[
    (sales_df["InvoiceDate"].dt.date >= start_date) &
    (sales_df["InvoiceDate"].dt.date <= end_date) &
    (sales_df["Country"].isin(selected_countries))
].copy()


# --------------------------------------------------
# EXECUTIVE KPIs
# --------------------------------------------------
st.header("Executive Overview")

total_revenue = filtered_sales["LineValue"].sum()
total_invoices = filtered_sales["InvoiceNo"].nunique()
total_customers = filtered_sales["CustomerID"].nunique()
total_units = filtered_sales["Quantity"].sum()

average_order_value = (
    total_revenue / total_invoices if total_invoices else 0
)

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric("Revenue", f"£{total_revenue:,.2f}")
k2.metric("Invoices", f"{total_invoices:,}")
k3.metric("Customers", f"{total_customers:,}")
k4.metric("Units Sold", f"{total_units:,.0f}")
k5.metric("Average Order Value", f"£{average_order_value:,.2f}")

st.caption(
    "Revenue represents completed-sale line values. It is not profit. "
    "Returns and cancellations are reported separately below."
)


# --------------------------------------------------
# MONTHLY REVENUE TREND
# --------------------------------------------------
st.divider()
st.header("1. Revenue Trend")

if not filtered_sales.empty:
    monthly = (
        filtered_sales
        .assign(Month=filtered_sales["InvoiceDate"].dt.to_period("M").astype(str))
        .groupby("Month", as_index=False)["LineValue"]
        .sum()
        .sort_values("Month")
    )

    fig_monthly = px.line(
        monthly,
        x="Month",
        y="LineValue",
        markers=True,
        title="Monthly Revenue",
        labels={"LineValue": "Revenue (£)", "Month": "Month"}
    )
    fig_monthly.update_layout(
        xaxis_title="Month",
        yaxis_title="Revenue (£)"
    )
    st.plotly_chart(fig_monthly, use_container_width=True)
else:
    st.info("No sales match the selected filters.")


# --------------------------------------------------
# COUNTRY AND PRODUCT ANALYSIS
# --------------------------------------------------
st.divider()
st.header("2. Country and Product Performance")

left, right = st.columns(2)

with left:
    country_sales = (
        filtered_sales.groupby("Country", as_index=False)["LineValue"]
        .sum()
        .sort_values("LineValue", ascending=False)
        .head(10)
    )

    fig_country = px.bar(
        country_sales.sort_values("LineValue"),
        x="LineValue",
        y="Country",
        orientation="h",
        title="Top 10 Countries by Revenue",
        labels={"LineValue": "Revenue (£)"}
    )
    st.plotly_chart(fig_country, use_container_width=True)

with right:
    # Exclude DOTCOM POSTAGE from merchandise product rankings.
    merchandise = filtered_sales[
        (filtered_sales["StockCode"].astype(str).str.upper() != "DOT") &
        (
            filtered_sales["Description"]
            .fillna("")
            .str.upper() != "DOTCOM POSTAGE"
        )
    ]

    product_sales = (
        merchandise.groupby("Description", as_index=False)["LineValue"]
        .sum()
        .sort_values("LineValue", ascending=False)
        .head(10)
    )

    fig_product = px.bar(
        product_sales.sort_values("LineValue"),
        x="LineValue",
        y="Description",
        orientation="h",
        title="Top 10 Merchandise Products by Revenue",
        labels={"LineValue": "Revenue (£)", "Description": "Product"}
    )
    st.plotly_chart(fig_product, use_container_width=True)


# --------------------------------------------------
# CUSTOMER ANALYSIS
# --------------------------------------------------
st.divider()
st.header("3. Customer Analysis")

customer_sales = filtered_sales.dropna(subset=["CustomerID"]).copy()

if not customer_sales.empty:
    customer_summary = (
        customer_sales.groupby("CustomerID")
        .agg(
            InvoiceCount=("InvoiceNo", "nunique"),
            Revenue=("LineValue", "sum")
        )
        .reset_index()
    )

    # Illustrative segments based on invoice frequency.
    customer_summary["Segment"] = "Occasional"
    customer_summary.loc[
        customer_summary["InvoiceCount"] >= 3, "Segment"
    ] = "Repeat"
    customer_summary.loc[
        customer_summary["InvoiceCount"] >= 10, "Segment"
    ] = "Frequent"

    segment_summary = (
        customer_summary.groupby("Segment", as_index=False)
        .agg(
            Customers=("CustomerID", "count"),
            Revenue=("Revenue", "sum")
        )
    )

    c1, c2 = st.columns(2)

    with c1:
        fig_segment = px.pie(
            segment_summary,
            names="Segment",
            values="Customers",
            title="Customer Distribution by Segment",
            hole=0.45
        )
        st.plotly_chart(fig_segment, use_container_width=True)

    with c2:
        fig_segment_revenue = px.bar(
            segment_summary,
            x="Segment",
            y="Revenue",
            title="Revenue by Customer Segment",
            labels={"Revenue": "Revenue (£)"}
        )
        st.plotly_chart(fig_segment_revenue, use_container_width=True)

    st.caption(
        "Segments are illustrative: Occasional = 1–2 invoices, "
        "Repeat = 3–9 invoices, Frequent = 10 or more invoices "
        "within the selected date range."
    )
else:
    st.info("No identified customers match the selected filters.")


# --------------------------------------------------
# RETURNS AND CANCELLATIONS
# --------------------------------------------------
st.divider()
st.header("4. Returns and Cancellations")

def filter_support_data(df):
    result = df.copy()

    if "InvoiceDate" in result.columns:
        result = result[
            (result["InvoiceDate"].dt.date >= start_date) &
            (result["InvoiceDate"].dt.date <= end_date)
        ]

    if "Country" in result.columns:
        result = result[result["Country"].isin(selected_countries)]

    return result


filtered_returns = filter_support_data(returns_df)
filtered_cancellations = filter_support_data(cancellations_df)

if "ReturnValue" in filtered_returns.columns:
    return_value = pd.to_numeric(
        filtered_returns["ReturnValue"], errors="coerce"
    ).fillna(0).sum()
elif {"Quantity", "UnitPrice"}.issubset(filtered_returns.columns):
    return_value = (
        filtered_returns["Quantity"].abs() *
        filtered_returns["UnitPrice"]
    ).sum()
else:
    return_value = 0

r1, r2, r3 = st.columns(3)

r1.metric("Return / Credit Records", f"{len(filtered_returns):,}")
r2.metric("Return / Credit Value", f"£{return_value:,.2f}")
r3.metric("Cancellation Records", f"{len(filtered_cancellations):,}")

if (
    not filtered_returns.empty
    and "Country" in filtered_returns.columns
    and "ReturnValue" in filtered_returns.columns
):
    return_by_country = (
        filtered_returns.groupby("Country", as_index=False)["ReturnValue"]
        .sum()
        .sort_values("ReturnValue", ascending=False)
        .head(10)
    )

    fig_returns = px.bar(
        return_by_country,
        x="Country",
        y="ReturnValue",
        title="Return / Credit Value by Country",
        labels={"ReturnValue": "Return / Credit Value (£)"}
    )
    st.plotly_chart(fig_returns, use_container_width=True)


# --------------------------------------------------
# LIKE-FOR-LIKE BUSINESS COMPARISON
# --------------------------------------------------
st.divider()
st.header("5. Business Insight: Comparable December Period")

st.write(
    "The dataset ends on 9 December 2011. Comparing the first nine days "
    "of November and December avoids treating December as a complete month."
)

comparison = sales_df[
    (sales_df["InvoiceDate"].dt.year == 2011) &
    (sales_df["InvoiceDate"].dt.day <= 9) &
    (sales_df["InvoiceDate"].dt.month.isin([11, 12]))
]

nov_revenue = comparison.loc[
    comparison["InvoiceDate"].dt.month == 11, "LineValue"
].sum()

dec_revenue = comparison.loc[
    comparison["InvoiceDate"].dt.month == 12, "LineValue"
].sum()

change_pct = (
    (dec_revenue - nov_revenue) / nov_revenue * 100
    if nov_revenue else 0
)

b1, b2, b3 = st.columns(3)

b1.metric("Nov 1–9 Revenue", f"£{nov_revenue:,.2f}")
b2.metric("Dec 1–9 Revenue", f"£{dec_revenue:,.2f}")
b3.metric("Comparable Revenue Change", f"{change_pct:+.2f}%")

st.info(
    "Interpretation: this is a like-for-like nine-day comparison, "
    "not a full-month growth rate. Country and product declines can "
    "occur even when total comparable revenue increases."
)


# --------------------------------------------------
# DATA QUALITY AND METHODOLOGY
# --------------------------------------------------
st.divider()
st.header("6. Data Notes and Methodology")

st.markdown("""
- **Source:** UCI Online Retail transaction dataset.
- **Period:** December 2010 to December 2011.
- **Revenue:** Quantity × Unit Price for completed-sale records.
- **Returns:** Reported separately from completed sales.
- **Cancellations:** Reported separately from completed sales.
- **Product ranking:** DOTCOM POSTAGE is excluded from merchandise rankings.
- **Profit:** Not calculated because product cost data is not provided.
- **Customer segments:** Frequency-based illustrative categories, not official company classifications.
""")

st.caption(
    "Built with Python, Pandas, Plotly and Streamlit. "
    "For analytical and portfolio demonstration purposes."
)
