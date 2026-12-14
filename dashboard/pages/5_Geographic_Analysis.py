
import streamlit as st
import pandas as pd
from db_connection import load_data

st.set_page_config(
    page_title="Geographic Analysis",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Geographic Analysis")
st.subheader("Borough-wise Complaint Distribution and Location Analysis")

df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")
    st.stop()

# Prepare geographic data
df["latitude"] = pd.to_numeric(df["latitude"], errors="coerce")
df["longitude"] = pd.to_numeric(df["longitude"], errors="coerce")

df["borough"] = df["borough"].fillna("Unspecified")

df["valid_location"] = (
    df["latitude"].notna()
    & df["longitude"].notna()
    & df["latitude"].between(-90, 90)
    & df["longitude"].between(-180, 180)
)

# Borough-wise analysis
geo_summary = (
    df.groupby("borough", dropna=False)
    .agg(
        total_requests=("unique_key", "nunique"),
        valid_locations=("valid_location", "sum")
    )
    .reset_index()
)

geo_summary["missing_locations"] = (
    geo_summary["total_requests"] - geo_summary["valid_locations"]
)

geo_summary["location_percentage"] = (
    geo_summary["valid_locations"]
    / geo_summary["total_requests"] * 100
).round(2)

st.divider()

st.header("1. Borough-wise Complaint Distribution")

st.bar_chart(
    geo_summary.set_index("borough")["total_requests"],
    horizontal=True
)

st.header("2. Valid Geographic Locations")

st.bar_chart(
    geo_summary.set_index("borough")["valid_locations"],
    horizontal=True
)

st.header("3. Geographic Analysis Summary")

col1, col2, col3 = st.columns(3)

total_requests = geo_summary["total_requests"].sum()
valid_locations = geo_summary["valid_locations"].sum()
missing_locations = total_requests - valid_locations

col1.metric("Total Requests", f"{total_requests:,}")
col2.metric("Valid Locations", f"{valid_locations:,}")
col3.metric("Missing Locations", f"{missing_locations:,}")

st.divider()

st.header("4. Borough-wise Geographic Data")

st.dataframe(geo_summary, width="stretch", hide_index=True)

st.caption(
    "Note: Requests without valid latitude and longitude are excluded "
    "from valid-location counts. Borough totals include these requests."
)
