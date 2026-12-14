
import streamlit as st
import pandas as pd

from db_connection import load_data

st.set_page_config(
    page_title="URBAN PULSE",
    page_icon="🏙️",
    layout="wide"
)

st.title("🏙️ URBAN PULSE")
st.subheader("Citizen Complaint Intelligence & Resolution Analytics")
st.markdown("---")

df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")

else:
    st.success("MySQL database connected successfully!")

    df["created_date"] = pd.to_datetime(
        df["created_date"], errors="coerce"
    )

    df["status"] = df["status"].fillna("").str.strip().str.lower()

    df["resolution_hours"] = pd.to_numeric(
        df["resolution_hours"], errors="coerce"
    )

    # Sidebar filters
    st.sidebar.title("🔍 Filters")

    valid_dates = df["created_date"].dropna()

    if not valid_dates.empty:
        date_range = st.sidebar.date_input(
            "Select Date Range",
            value=(
                valid_dates.min().date(),
                valid_dates.max().date()
            )
        )
    else:
        date_range = ()

    boroughs = ["All"] + sorted(
        df["borough"].dropna().unique().tolist()
    )

    selected_borough = st.sidebar.selectbox(
        "Select Borough",
        boroughs
    )

    categories = ["All"] + sorted(
        df["complaint_type"].dropna().unique().tolist()
    )

    selected_category = st.sidebar.selectbox(
        "Select Complaint Type",
        categories
    )

    # Apply filters
    filtered_df = df.copy()

    if len(date_range) == 2:
        start_date, end_date = date_range

        filtered_df = filtered_df[
            (filtered_df["created_date"].dt.date >= start_date) &
            (filtered_df["created_date"].dt.date <= end_date)
        ]

    if selected_borough != "All":
        filtered_df = filtered_df[
            filtered_df["borough"] == selected_borough
        ]

    if selected_category != "All":
        filtered_df = filtered_df[
            filtered_df["complaint_type"] == selected_category
        ]

    # KPI calculations
    if filtered_df.empty:
        st.warning("No records found for the selected filters.")

    else:
        total_requests = filtered_df["unique_key"].nunique()

        closed_requests = (
            filtered_df["status"] == "closed"
        ).sum()

        open_requests = (
            filtered_df["status"] != "closed"
        ).sum()

        closure_rate = (
            closed_requests / len(filtered_df) * 100
        )

        valid_resolution = (
            filtered_df["resolution_hours"].dropna()
        )

        median_resolution = (
            valid_resolution.median()
            if not valid_resolution.empty else 0
        )

        delayed_percentage = (
            (valid_resolution > 72).sum()
            / len(valid_resolution) * 100
            if not valid_resolution.empty else 0
        )

        st.subheader("📊 Key Performance Indicators")

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric("Total Requests", f"{total_requests:,}")
        col2.metric("Closure Rate", f"{closure_rate:.2f}%")
        col3.metric("Open / Unresolved", f"{open_requests:,}")
        col4.metric("Median Resolution", f"{median_resolution:.2f} hrs")
        col5.metric("Resolution >72 hrs", f"{delayed_percentage:.2f}%")

        st.markdown("---")

        st.subheader("Dataset Preview")
        st.dataframe(
            filtered_df.head(10),
            use_container_width=True
        )

        st.write("Filtered Records:", len(filtered_df))
