import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="RetailFlow Analytics",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"


# -----------------------------
# Load Data
# -----------------------------
@st.cache_data
def load_data():
    orders = pd.read_csv(DATA_DIR / "orders.csv")
    customers = pd.read_csv(DATA_DIR / "customers.csv")
    products = pd.read_csv(DATA_DIR / "products.csv")
    payments = pd.read_csv(DATA_DIR / "payments.csv")
    returns = pd.read_csv(DATA_DIR / "returns.csv")

    return orders, customers, products, payments, returns


try:
    orders, customers, products, payments, returns = load_data()
except Exception as e:
    st.error(f"Could not load data: {e}")
    st.stop()


# -----------------------------
# Title
# -----------------------------
st.title("📊 RetailFlow Analytics Dashboard")
st.caption("Retail data engineering & business analytics platform")


# -----------------------------
# Prepare Orders
# -----------------------------
orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)

# Detect revenue column
possible_revenue = ["amount", "total_amount", "order_amount", "sales"]

revenue_column = None

for column in possible_revenue:
    if column in orders.columns:
        revenue_column = column
        break

if revenue_column is None:
    numeric_columns = orders.select_dtypes(
        include="number"
    ).columns.tolist()

    if numeric_columns:
        revenue_column = numeric_columns[-1]

if revenue_column is None:
    st.error("Revenue column could not be detected in orders.csv")
    st.stop()


orders["revenue"] = pd.to_numeric(
    orders[revenue_column],
    errors="coerce"
).fillna(0)


# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("🔎 Filters")

if orders["order_date"].notna().any():

    min_date = orders["order_date"].min().date()
    max_date = orders["order_date"].max().date()

    date_range = st.sidebar.date_input(
        "Order Date",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if len(date_range) == 2:
        start_date, end_date = date_range

        filtered_orders = orders[
            (orders["order_date"].dt.date >= start_date)
            & (orders["order_date"].dt.date <= end_date)
        ].copy()

    else:
        filtered_orders = orders.copy()

else:
    filtered_orders = orders.copy()


# -----------------------------
# KPI Calculations
# -----------------------------
total_revenue = filtered_orders["revenue"].sum()
total_orders = len(filtered_orders)

total_customers = len(customers)

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0
    else 0
)

total_returns = len(returns)

return_rate = (
    (total_returns / total_orders) * 100
    if total_orders > 0
    else 0
)


# -----------------------------
# KPI Cards
# -----------------------------
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "💰 Revenue",
    f"₹{total_revenue:,.0f}"
)

col2.metric(
    "🛒 Orders",
    f"{total_orders:,}"
)

col3.metric(
    "👥 Customers",
    f"{total_customers:,}"
)

col4.metric(
    "💵 Avg Order Value",
    f"₹{average_order_value:,.0f}"
)

col5.metric(
    "🔄 Return Rate",
    f"{return_rate:.2f}%"
)


st.divider()


# -----------------------------
# Revenue Trend
# -----------------------------
st.subheader("📈 Revenue Trend")

daily_revenue = (
    filtered_orders
    .dropna(subset=["order_date"])
    .groupby(
        filtered_orders["order_date"].dt.date
    )["revenue"]
    .sum()
    .reset_index()
)

daily_revenue.columns = ["date", "revenue"]

if not daily_revenue.empty:

    fig = px.line(
        daily_revenue,
        x="date",
        y="revenue",
        markers=True,
        title="Daily Revenue"
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Revenue",
        hovermode="x unified"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# -----------------------------
# Product Analysis
# -----------------------------
st.subheader("🏆 Product Performance")

product_column = None

for column in ["product_id", "product", "product_name"]:
    if column in filtered_orders.columns:
        product_column = column
        break

if product_column:

    product_sales = (
        filtered_orders
        .groupby(product_column)["revenue"]
        .sum()
        .reset_index()
        .sort_values(
            "revenue",
            ascending=False
        )
        .head(10)
    )

    fig = px.bar(
        product_sales,
        x="revenue",
        y=product_column,
        orientation="h",
        title="Top 10 Products by Revenue"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info(
        "Product column was not found in orders.csv."
    )


# -----------------------------
# Category Analysis
# -----------------------------
st.subheader("📦 Category Revenue")

category_column = None

for column in ["category", "category_name", "product_category"]:
    if column in filtered_orders.columns:
        category_column = column
        break

if category_column:

    category_sales = (
        filtered_orders
        .groupby(category_column)["revenue"]
        .sum()
        .reset_index()
        .sort_values(
            "revenue",
            ascending=False
        )
    )

    fig = px.pie(
        category_sales,
        names=category_column,
        values="revenue",
        title="Revenue by Category"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info(
        "Category information is not available directly in orders.csv."
    )


# -----------------------------
# Payment Analysis
# -----------------------------
st.subheader("💳 Payment Analysis")

if not payments.empty:

    payment_column = None

    for column in [
        "payment_status",
        "status",
        "payment_method"
    ]:
        if column in payments.columns:
            payment_column = column
            break

    if payment_column:

        payment_summary = (
            payments[payment_column]
            .value_counts()
            .reset_index()
        )

        payment_summary.columns = [
            payment_column,
            "count"
        ]

        fig = px.bar(
            payment_summary,
            x=payment_column,
            y="count",
            title="Payment Status / Method Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "Payment status/method column not found."
        )


# -----------------------------
# Return Analysis
# -----------------------------
st.subheader("🔄 Returns Overview")

if not returns.empty:

    st.metric(
        "Total Returned Orders",
        f"{total_returns:,}"
    )

    st.dataframe(
        returns.head(20),
        use_container_width=True
    )

else:

    st.success("No returned orders found.")


# -----------------------------
# Data Preview
# -----------------------------
with st.expander("🔍 View Raw Order Data"):

    st.dataframe(
        filtered_orders.head(100),
        use_container_width=True
    )


st.caption(
    "RetailFlow | Python • Pandas • PostgreSQL • SQL • Streamlit"
)