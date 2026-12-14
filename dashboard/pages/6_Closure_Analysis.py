
import streamlit as st
import pandas as pd
from db_connection import load_data

st.set_page_config(
    page_title="Closure Analysis",
    page_icon="✅",
    layout="wide"
)

st.title("✅ Closure Analysis")
st.subheader("Complaint Closure Rate and Borough-wise Performance")

df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")
    st.stop()

# Standardize status and borough
df["status"] = df["status"].fillna("UNSPECIFIED").str.strip().str.upper()
df["borough"] = df["borough"].fillna("Unspecified")

# Closure classification
df["is_closed_status"] = df["status"] == "CLOSED"

total_requests = df["unique_key"].nunique()
closed_requests = df.loc[df["is_closed_status"], "unique_key"].nunique()
unresolved_requests = total_requests - closed_requests

closure_rate = (
    closed_requests / total_requests * 100
    if total_requests > 0 else 0
)

st.divider()

st.header("1. Overall Closure Performance")

col1, col2, col3 = st.columns(3)

col1.metric("Total Requests", f"{total_requests:,}")
col2.metric("Closed Requests", f"{closed_requests:,}")
col3.metric("Unresolved Requests", f"{unresolved_requests:,}")

st.metric("Overall Closure Rate", f"{closure_rate:.2f}%")

st.divider()

st.header("2. Borough-wise Closure Rate")

borough_summary = (
    df.groupby("borough")
    .agg(
        total_requests=("unique_key", "nunique"),
        closed_requests=("is_closed_status", "sum")
    )
    .reset_index()
)

borough_summary["unresolved_requests"] = (
    borough_summary["total_requests"]
    - borough_summary["closed_requests"]
)

borough_summary["closure_rate"] = (
    borough_summary["closed_requests"]
    / borough_summary["total_requests"] * 100
).round(2)

borough_summary = borough_summary.sort_values(
    "closure_rate", ascending=False
)

st.bar_chart(
    borough_summary.set_index("borough")["closure_rate"],
    horizontal=True
)

st.header("3. Closure Rate Comparison")

st.dataframe(
    borough_summary,
    width="stretch",
    hide_index=True
)

st.divider()

st.header("4. Complaint Status Distribution")

status_summary = (
    df["status"]
    .value_counts()
    .rename_axis("status")
    .reset_index(name="request_count")
)

st.bar_chart(
    status_summary.set_index("status")["request_count"],
    horizontal=True
)

st.dataframe(status_summary, width="stretch", hide_index=True)

st.caption(
    "Note: Closure rate is calculated using records whose status is CLOSED. "
    "Unresolved requests include every record whose status is not CLOSED. "
    "Closure does not necessarily mean citizen satisfaction."
)
