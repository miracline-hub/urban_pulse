
import streamlit as st
import pandas as pd

from db_connection import load_data

st.set_page_config(
    page_title="Complaint Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Complaint Analysis")
st.subheader("NYC 311 Citizen Complaint Analysis")
st.markdown("---")

df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")

else:
    st.success("MySQL database connected successfully!")

    # 1. Top 10 Complaint Categories
    st.header("1. Top 10 Complaint Categories")

    category_data = (
        df["complaint_type"]
        .dropna()
        .value_counts()
        .head(10)
        .reset_index()
    )

    category_data.columns = ["Complaint Type", "Request Count"]

    st.bar_chart(
        category_data.set_index("Complaint Type"),
        horizontal=True
    )

    st.dataframe(category_data, width="stretch", hide_index=True)

    st.markdown("---")

    # 2. Agency Workload
    st.header("2. Agency Workload Analysis")

    agency_data = (
        df["agency"]
        .dropna()
        .value_counts()
        .head(10)
        .reset_index()
    )

    agency_data.columns = ["Agency", "Request Count"]

    st.bar_chart(
        agency_data.set_index("Agency"),
        horizontal=True
    )

    st.dataframe(agency_data, width="stretch", hide_index=True)

    st.markdown("---")

    # 3. Borough-wise Complaint Distribution
    st.header("3. Borough-wise Complaint Distribution")

    borough_data = (
        df["borough"]
        .fillna("Unspecified")
        .value_counts()
        .reset_index()
    )

    borough_data.columns = ["Borough", "Request Count"]

    st.bar_chart(
        borough_data.set_index("Borough")
    )

    st.dataframe(borough_data, width="stretch", hide_index=True)

    st.markdown("---")

    st.subheader("Analysis Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Requests",
        f"{df['unique_key'].nunique():,}"
    )

    col2.metric(
        "Unique Complaint Types",
        f"{df['complaint_type'].nunique():,}"
    )

    col3.metric(
        "Agencies",
        f"{df['agency'].nunique():,}"
    )
