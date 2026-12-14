
import streamlit as st
import pandas as pd
from db_connection import load_data

st.set_page_config(
    page_title="Priority Analysis",
    page_icon="🚨",
    layout="wide"
)

st.title("🚨 Priority Analysis")
st.subheader("Identifying High-Volume Complaints with Long Resolution Times")

df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")
    st.stop()

# Prepare data
df["complaint_type"] = df["complaint_type"].fillna("Unspecified")
df["resolution_hours"] = pd.to_numeric(
    df["resolution_hours"], errors="coerce"
)

# Remove invalid resolution values for this analysis
valid_df = df[
    df["resolution_hours"].notna()
    & (df["resolution_hours"] >= 0)
].copy()

# Calculate complaint category statistics
priority_summary = (
    valid_df.groupby("complaint_type")
    .agg(
        total_requests=("unique_key", "nunique"),
        median_resolution_hours=("resolution_hours", "median"),
        average_resolution_hours=("resolution_hours", "mean")
    )
    .reset_index()
)

# Identify high-volume and long-resolution categories
volume_threshold = priority_summary["total_requests"].quantile(0.75)
resolution_threshold = priority_summary[
    "median_resolution_hours"
].quantile(0.75)

priority_summary["priority_category"] = "Other"

priority_summary.loc[
    (priority_summary["total_requests"] >= volume_threshold)
    & (
        priority_summary["median_resolution_hours"]
        >= resolution_threshold
    ),
    "priority_category"
] = "High Volume & Long Resolution"

priority_df = priority_summary[
    priority_summary["priority_category"]
    == "High Volume & Long Resolution"
].sort_values(
    "total_requests", ascending=False
)

st.divider()

st.header("1. Priority Analysis Thresholds")

col1, col2 = st.columns(2)

col1.metric("High-Volume Threshold", f"{volume_threshold:.0f} requests")
col2.metric(
    "Long-Resolution Threshold",
    f"{resolution_threshold:.2f} hours"
)

st.caption(
    "Categories are identified using the 75th percentile of request volume "
    "and median resolution time across complaint categories."
)

st.divider()

st.header("2. High-Volume & Long-Resolution Complaints")

if priority_df.empty:
    st.info("No complaint categories meet both thresholds.")
else:
    st.dataframe(
        priority_df,
        width="stretch",
        hide_index=True
    )

    st.bar_chart(
        priority_df.set_index("complaint_type")[
            "total_requests"
        ],
        horizontal=True
    )

    st.bar_chart(
        priority_df.set_index("complaint_type")[
            "median_resolution_hours"
        ],
        horizontal=True
    )

st.divider()

st.header("3. All Complaint Categories")

st.dataframe(
    priority_summary.sort_values(
        "total_requests", ascending=False
    ),
    width="stretch",
    hide_index=True
)

st.download_button(
    "Download Priority Analysis CSV",
    data=priority_summary.to_csv(index=False).encode("utf-8"),
    file_name="priority_analysis.csv",
    mime="text/csv"
)

st.caption(
    "Note: This is a project-defined priority indicator, not an official "
    "NYC emergency or service-priority classification."
)
