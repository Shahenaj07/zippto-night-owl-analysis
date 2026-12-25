import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Zippto Night Owl Analytics",
    page_icon="🌙",
    layout="wide"
)

# Project paths
PROJECT_PATH = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_PATH / "outputs"

# Load cleaned data
orders = pd.read_csv(DATA_PATH / "delivered_orders.csv")
experiment = pd.read_csv(
    PROJECT_PATH / "dataset" / "experiment_assignment.csv"
)

orders = orders.merge(
    experiment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="left"
)

# Convert timestamp
orders["created_at_ist"] = pd.to_datetime(
    orders["created_at_ist"]
)

# Create time fields
orders["hour"] = orders["created_at_ist"].dt.hour
orders["week"] = (
    orders["created_at_ist"]
    .dt.to_period("W")
    .astype(str)
)

orders["period"] = orders["hour"].apply(
    lambda x: "Night" if 0 <= x <= 3 else "Day"
)

# Dashboard title
st.title("🌙 Zippto Night Owl Analytics")
st.caption(
    "Night delivery performance | Business analysis dashboard"
)

st.success("Cleaned dataset loaded successfully!")

st.write("Dataset shape:", orders.shape)
st.divider()
st.subheader("Dashboard Filters")

# City filter
cities = ["All"] + sorted(orders["city"].dropna().unique().tolist())
selected_city = st.selectbox("Select City", cities)

# Period filter
periods = ["All", "Night", "Day"]
selected_period = st.selectbox("Select Period", periods)

# Hour filter
hours = ["All"] + sorted(orders["hour"].unique().tolist())
selected_hour = st.selectbox("Select Hour", hours)

# Week filter
weeks = ["All"] + sorted(orders["week"].unique().tolist())
selected_week = st.selectbox("Select Week", weeks)

experiment_groups = (
    ["All"] + sorted(orders["experiment_group"].dropna().unique().tolist())
)

selected_group = st.selectbox(
    "Experiment Group",
    experiment_groups
)

if selected_group != "All":
    filtered_orders = filtered_orders[
        filtered_orders["experiment_group"] == selected_group
    ]

# Apply filters
filtered_orders = orders.copy()

if selected_city != "All":
    filtered_orders = filtered_orders[
        filtered_orders["city"] == selected_city
    ]

if selected_period != "All":
    filtered_orders = filtered_orders[
        filtered_orders["period"] == selected_period
    ]

if selected_hour != "All":
    filtered_orders = filtered_orders[
        filtered_orders["hour"] == selected_hour
    ]

if selected_week != "All":
    filtered_orders = filtered_orders[
        filtered_orders["week"] == selected_week
    ]

st.write("Filtered orders:", len(filtered_orders))
st.divider()
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

total_orders = len(filtered_orders)
total_gmv = filtered_orders["gmv"].sum()
average_aov = filtered_orders["gmv"].mean()
on_time_rate = (
    filtered_orders["delivered_minutes"]
    .le(filtered_orders["promised_minutes"])
    .mean() * 100
)

col1.metric("Delivered Orders", f"{total_orders:,}")
col2.metric("Total GMV", f"₹{total_gmv:,.0f}")
col3.metric("Average AOV", f"₹{average_aov:,.2f}")
col4.metric("On-Time Delivery", f"{on_time_rate:.2f}%")
st.divider()
st.subheader("Night vs Day Performance")

period_summary = (
    filtered_orders.groupby("period")
    .agg(
        total_orders=("order_id", "count"),
        average_gmv=("gmv", "mean"),
        average_delivery_time=("delivered_minutes", "mean")
    )
    .reset_index()
)

fig = px.bar(
    period_summary,
    x="period",
    y="total_orders",
    color="period",
    title="Delivered Orders: Night vs Day",
    text="total_orders"
)

st.plotly_chart(fig, use_container_width=True)

st.dataframe(period_summary, use_container_width=True)
st.divider()
st.subheader("City-wise Performance")

city_summary = (
    filtered_orders.groupby("city")
    .agg(
        total_orders=("order_id", "count"),
        total_gmv=("gmv", "sum"),
        average_aov=("gmv", "mean"),
        on_time_rate=(
            "delivered_minutes",
            lambda x: (
                x <= filtered_orders.loc[x.index, "promised_minutes"]
            ).mean() * 100
        )
    )
    .reset_index()
)

fig_city = px.bar(
    city_summary,
    x="city",
    y="total_orders",
    color="city",
    title="Delivered Orders by City",
    text="total_orders"
)

st.plotly_chart(fig_city, use_container_width=True)

st.dataframe(city_summary.round(2), use_container_width=True)
st.divider()
st.subheader("Hourly Demand Analysis")

hourly_summary = (
    filtered_orders.groupby("hour")
    .agg(
        total_orders=("order_id", "count"),
        average_gmv=("gmv", "mean")
    )
    .reset_index()
)

fig_hour = px.line(
    hourly_summary,
    x="hour",
    y="total_orders",
    markers=True,
    title="Orders by Hour"
)

fig_hour.update_xaxes(
    tickmode="linear",
    dtick=1
)

st.plotly_chart(fig_hour, use_container_width=True)

st.dataframe(hourly_summary.round(2), use_container_width=True)
st.divider()
st.subheader("Weekly Order Trend")

weekly_summary = (
    filtered_orders.groupby(["week", "period"])
    .size()
    .reset_index(name="total_orders")
)

fig_week = px.line(
    weekly_summary,
    x="week",
    y="total_orders",
    color="period",
    markers=True,
    title="Weekly Night vs Day Orders"
)

st.plotly_chart(fig_week, use_container_width=True)
st.divider()
st.subheader("Order-Level Details")

detail_columns = [
    "order_id",
    "customer_id",
    "city",
    "created_at_ist",
    "period",
    "hour",
    "gmv",
    "discount",
    "delivered_minutes",
    "promised_minutes",
    "experiment_group"
]

st.dataframe(
    filtered_orders[detail_columns],
    use_container_width=True,
    hide_index=True
)

st.caption(
    f"Showing {len(filtered_orders):,} filtered delivered orders."
)