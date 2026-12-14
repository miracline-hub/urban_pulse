import streamlit as st
import pandas as pd
from db_connection import load_data

st.set_page_config(
    page_title="Statistical Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Statistical Analysis")
st.markdown("Descriptive Statistical Analysis of NYC 311 Requests")
st.markdown("---")

df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")

else:
    df["resolution_hours"] = pd.to_numeric(
        df["resolution_hours"], errors="coerce"
    )

    data = df["resolution_hours"].dropna()

    if data.empty:
        st.warning("No valid resolution data available.")

    else:
        st.subheader("Resolution Hours – Descriptive Statistics")

        statistics = {
            "Mean": data.mean(),
            "Median": data.median(),
            "Mode": data.mode().iloc[0],
            "Minimum": data.min(),
            "Maximum": data.max(),
            "Range": data.max() - data.min(),
            "Variance": data.var(),
            "Standard Deviation": data.std(),
            "Q1 (25%)": data.quantile(0.25),
            "Q2 (50%)": data.quantile(0.50),
            "Q3 (75%)": data.quantile(0.75),
            "IQR": data.quantile(0.75) - data.quantile(0.25)
        }

        result = pd.DataFrame(
            statistics.items(),
            columns=["Statistical Measure", "Value"]
        )

        result["Value"] = result["Value"].round(2)

        st.dataframe(result, width="stretch")

        st.subheader("Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric("Valid Records", f"{len(data):,}")
        col2.metric("Mean Resolution", f"{data.mean():.2f} hrs")
        col3.metric("Median Resolution", f"{data.median():.2f} hrs")