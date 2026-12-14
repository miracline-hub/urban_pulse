
import streamlit as st
import pandas as pd
from db_connection import load_data

st.set_page_config(
    page_title="Time Analysis - URBAN PULSE",
    page_icon="🕒",
    layout="wide"
)

st.title("🕒 Time-Based Complaint Analysis")
st.subheader("Monthly, Weekday and Hourly Complaint Patterns")
st.markdown("---")

df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")
    st.stop()

df["created_date"] = pd.to_datetime(
    df["created_date"], errors="coerce"
)

df = df.dropna(subset=["created_date"]).copy()

# Extract time features
df["Month"] = df["created_date"].dt.to_period("M").astype(str)
df["Weekday"] = df["created_date"].dt.day_name()
df["Hour"] = df["created_date"].dt.hour

# 1. Monthly Analysis
st.header("1. Monthly Complaint Analysis")

monthly = (
    df.groupby("Month")
    .size()
    .reset_index(name="Request Count")
    .sort_values("Month")
)

st.line_chart(
    monthly.set_index("Month")["Request Count"]
)

st.dataframe(monthly, use_container_width=True)

st.info(
    "Sampling Note: The dataset was extracted using approximately "
    "equal monthly samples. Therefore, monthly counts show the "
    "sample distribution and should not be interpreted as actual "
    "citywide monthly complaint demand."
)

st.markdown("---")

# 2. Weekday Analysis
st.header("2. Weekday Complaint Analysis")

weekday_order = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
]

weekday = (
    df["Weekday"]
    .value_counts()
    .reindex(weekday_order, fill_value=0)
    .reset_index()
)

weekday.columns = ["Weekday", "Request Count"]

st.bar_chart(
    weekday.set_index("Weekday")["Request Count"]
)

st.dataframe(weekday, use_container_width=True)

st.markdown("---")

# 3. Hourly Analysis
st.header("3. Hourly Complaint Analysis")

hourly = (
    df.groupby("Hour")
    .size()
    .reindex(range(24), fill_value=0)
    .reset_index(name="Request Count")
)

hourly["Hour"] = hourly["Hour"].apply(
    lambda x: f"{x:02d}:00"
)

st.bar_chart(
    hourly.set_index("Hour")["Request Count"]
)

st.dataframe(hourly, use_container_width=True)

# Summary
st.markdown("---")
st.header("Time Analysis Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Busiest Weekday",
    weekday.loc[weekday["Request Count"].idxmax(), "Weekday"]
)

col2.metric(
    "Busiest Hour",
    hourly.loc[hourly["Request Count"].idxmax(), "Hour"]
)

col3.metric(
    "Total Records Analysed",
    f"{len(df):,}"
)
