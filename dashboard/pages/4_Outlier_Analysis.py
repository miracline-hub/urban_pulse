
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from db_connection import load_data

st.set_page_config(
    page_title="Outlier Analysis - URBAN PULSE",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Outlier Analysis")
st.subheader("IQR-Based Resolution Time Outlier Detection")
st.markdown("---")

df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")

else:
    df["resolution_hours"] = pd.to_numeric(
        df["resolution_hours"], errors="coerce"
    )

    valid_data = df["resolution_hours"].dropna()
    valid_data = valid_data[valid_data >= 0]

    if valid_data.empty:
        st.warning("No valid resolution data available.")

    else:
        q1 = valid_data.quantile(0.25)
        q3 = valid_data.quantile(0.75)
        iqr = q3 - q1

        lower_bound = q1 - (1.5 * iqr)
        upper_bound = q3 + (1.5 * iqr)

        outliers = valid_data[
            (valid_data < lower_bound) |
            (valid_data > upper_bound)
        ]

        st.subheader("1. IQR Statistical Summary")

        col1, col2, col3 = st.columns(3)
        col1.metric("Q1", f"{q1:.2f} hrs")
        col2.metric("Q3", f"{q3:.2f} hrs")
        col3.metric("IQR", f"{iqr:.2f} hrs")

        col4, col5, col6 = st.columns(3)
        col4.metric("Lower Bound", f"{lower_bound:.2f} hrs")
        col5.metric("Upper Bound", f"{upper_bound:.2f} hrs")
        col6.metric("Outlier Count", f"{len(outliers):,}")

        st.markdown("---")

        st.subheader("2. Outlier Distribution")

        outlier_summary = pd.DataFrame({
            "Category": ["Normal Records", "Potential Outliers"],
            "Count": [
                len(valid_data) - len(outliers),
                len(outliers)
            ]
        })

        st.bar_chart(
            outlier_summary.set_index("Category")
        )

        st.markdown("---")

        st.subheader("3. Resolution Time Boxplot")

        fig, ax = plt.subplots(figsize=(12, 3))

        ax.boxplot(
            valid_data.to_numpy(),
            vert=False,
            showfliers=True
        )

        ax.set_xlabel("Resolution Time (Hours)")
        ax.set_title("IQR-Based Resolution Time Boxplot")
        ax.grid(axis="x", alpha=0.3)

        st.pyplot(fig)
        plt.close(fig)

        st.markdown("---")

        st.subheader("4. Outlier Records")

        outlier_df = df.loc[
            outliers.index,
            [
                "unique_key",
                "complaint_type",
                "agency",
                "borough",
                "resolution_hours"
            ]
        ].sort_values(
            "resolution_hours",
            ascending=False
        )

        st.write("Potential outlier records:", len(outlier_df))

        st.dataframe(
            outlier_df.head(100),
            use_container_width=True
        )

        st.download_button(
            "Download Outlier Records CSV",
            data=outlier_df.to_csv(index=False),
            file_name="urban_pulse_outliers.csv",
            mime="text/csv"
        )

        st.info(
            "IQR identifies unusually long or short resolution times. "
            "These records are retained because outliers may represent "
            "genuine service delays."
        )
