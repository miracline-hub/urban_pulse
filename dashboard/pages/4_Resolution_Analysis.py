
import streamlit as st
import pandas as pd
from db_connection import load_data

st.set_page_config(
    page_title="Resolution Analysis - URBAN PULSE",
    page_icon="⏱️",
    layout="wide"
)

st.title("⏱️ Resolution Time Analysis")
st.subheader("Understanding Complaint Resolution Performance")
st.markdown("---")

df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")
    st.stop()

df["resolution_hours"] = pd.to_numeric(
    df["resolution_hours"], errors="coerce"
)

valid_df = df.dropna(
    subset=["resolution_hours"]
).copy()

valid_df = valid_df[
    valid_df["resolution_hours"] >= 0
]

if valid_df.empty:
    st.warning("No valid resolution records available.")
    st.stop()

# 1. Complaint Type-wise Median Resolution
st.header("1. Complaint Type-wise Median Resolution")

category_analysis = (
    valid_df.groupby("complaint_type")["resolution_hours"]
    .median()
    .reset_index()
)

category_analysis.columns = [
    "Complaint Type", "Median Resolution Hours"
]

category_analysis = category_analysis.sort_values(
    "Median Resolution Hours",
    ascending=False
)

top_categories = category_analysis.head(10)

st.bar_chart(
    top_categories.set_index("Complaint Type")
    ["Median Resolution Hours"]
)

st.dataframe(
    top_categories.round(2),
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

# 2. Agency-wise Median Resolution
st.header("2. Agency-wise Median Resolution")

agency_analysis = (
    valid_df.groupby("agency")["resolution_hours"]
    .median()
    .reset_index()
)

agency_analysis.columns = [
    "Agency", "Median Resolution Hours"
]

agency_analysis = agency_analysis.sort_values(
    "Median Resolution Hours",
    ascending=False
)

st.bar_chart(
    agency_analysis.set_index("Agency")
    ["Median Resolution Hours"]
)

st.dataframe(
    agency_analysis.round(2),
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

# 3. Summary
st.header("3. Resolution Analysis Summary")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Valid Resolution Records",
    f"{len(valid_df):,}"
)

col2.metric(
    "Overall Median Resolution",
    f"{valid_df['resolution_hours'].median():,.2f} hrs"
)

col3.metric(
    "Overall Mean Resolution",
    f"{valid_df['resolution_hours'].mean():,.2f} hrs"
)

st.info(
    "Median resolution time is used to reduce the influence "
    "of extremely long resolution records. Long durations "
    "should be investigated rather than automatically removed."
)
