
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales & Revenue Analytics Dashboard")
st.markdown("Interactive analysis of sales, revenue, profit and customer transactions.")

# Load dataset
df = pd.read_csv("sales_dataset.csv")

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

# Filter dataset
filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories))
]

# KPIs
total_revenue = filtered_df["Revenue"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()
avg_order_value = total_revenue / total_orders if total_orders else 0

# KPI cards
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Revenue", f"${total_revenue/1000:.1f}K")
col2.metric("Total Profit", f"${total_profit/1000:.1f}K")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Quantity Sold", f"{total_quantity:,}")
col5.metric("Average Order Value", f"${avg_order_value:,.0f}")

st.divider()

# Monthly revenue
filtered_df["Month"] = filtered_df["Order_Date"].dt.to_period("M").astype(str)

monthly_sales = filtered_df.groupby("Month")["Revenue"].sum().reset_index()

fig1 = px.line(
    monthly_sales,
    x="Month",
    y="Revenue",
    title="Monthly Revenue Trend",
    markers=True
)

# Category revenue
category_sales = filtered_df.groupby("Category")["Revenue"].sum().reset_index()

fig2 = px.bar(
    category_sales,
    x="Category",
    y="Revenue",
    color="Category",
    title="Revenue by Category"
)

# Regional revenue
region_sales = filtered_df.groupby("Region")["Revenue"].sum().reset_index()

fig3 = px.bar(
    region_sales,
    x="Region",
    y="Revenue",
    color="Region",
    title="Revenue by Region"
)

# Product profit
product_profit = filtered_df.groupby("Product")["Profit"].sum().reset_index()

fig4 = px.bar(
    product_profit,
    x="Product",
    y="Profit",
    color="Profit",
    title="Profit by Product"
)

# Payment method
payment_sales = filtered_df.groupby("Payment_Method")["Order_ID"].count().reset_index()

payment_sales.columns = ["Payment_Method", "Orders"]

fig5 = px.pie(
    payment_sales,
    names="Payment_Method",
    values="Orders",
    title="Payment Method Distribution",
    hole=0.4
)

# Display charts
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.plotly_chart(fig1, use_container_width=True)

with row1_col2:
    st.plotly_chart(fig2, use_container_width=True)

row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    st.plotly_chart(fig3, use_container_width=True)

with row2_col2:
    st.plotly_chart(fig4, use_container_width=True)

st.plotly_chart(fig5, use_container_width=True)

# Raw data
with st.expander("View Sales Dataset"):
    st.dataframe(filtered_df, use_container_width=True)

st.success("Dashboard loaded successfully!")
