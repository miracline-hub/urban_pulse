import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from db_connection import load_data

st.set_page_config(
    page_title="Visualizations",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Data Visualizations")
st.markdown("Resolution Time Distribution Analysis")
st.markdown("---")

df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")

else:
    df["resolution_hours"] = pd.to_numeric(
        df["resolution_hours"], errors="coerce"
    )

    data = df["resolution_hours"].dropna()
    data = data[data >= 0]

    if data.empty:
        st.warning("No valid resolution data available.")

    else:
        st.subheader("1. Resolution Hours Histogram")

        fig1, ax1 = plt.subplots(figsize=(10, 5))
        ax1.hist(data, bins=50)
        ax1.set_title("Distribution of Resolution Hours")
        ax1.set_xlabel("Resolution Hours")
        ax1.set_ylabel("Number of Requests")
        ax1.grid(axis="y", alpha=0.3)

        st.pyplot(fig1)
        plt.close(fig1)

        st.markdown("---")

        st.subheader("2. Resolution Hours Boxplot")

        fig2, ax2 = plt.subplots(figsize=(10, 4))
        ax2.boxplot(data, vert=False)
        ax2.set_title("Boxplot of Resolution Hours")
        ax2.set_xlabel("Resolution Hours")
        ax2.grid(axis="x", alpha=0.3)

        st.pyplot(fig2)
        plt.close(fig2)

        st.markdown("---")

        st.subheader("3. Visualization Insights")

        st.write(
            f"Total valid records: {len(data):,}"
        )

        st.write(
            f"Median resolution: {data.median():.2f} hours"
        )

        st.write(
            f"Maximum resolution: {data.max():.2f} hours"
        )

        st.info(
            "The resolution-time distribution is positively skewed. "
            "A small number of requests have very long resolution times."
        )