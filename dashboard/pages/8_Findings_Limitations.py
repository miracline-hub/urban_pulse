
import streamlit as st
from db_connection import load_data

st.set_page_config(
    page_title="Findings and Limitations",
    page_icon="📌",
    layout="wide"
)

st.title("📌 Project Findings & Limitations")
st.subheader("Urban Pulse – Citizen Complaint Intelligence & Resolution Analytics")

df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")
    st.stop()

st.header("1. Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", f"{len(df):,}")
col2.metric("Dataset Columns", "15")
col3.metric("Database", "MySQL")

st.write(
    "Source: NYC Open Data – 311 Service Requests from 2020 to Present."
)

st.divider()

st.header("2. Major Project Findings")

findings = [
    "The cleaned dataset contains 99,988 unique service request records.",
    "Illegal Parking is the most frequent complaint category, with 13,652 requests.",
    "NYPD has the highest recorded agency workload, with 44,129 requests.",
    "Brooklyn has the highest borough-wise request volume, with 30,110 requests.",
    "98,063 records have a CLOSED status, representing a closure rate of 98.07%.",
    "The median resolution time is approximately 6.62 hours.",
    "Approximately 26.60% of valid resolution records exceed 72 hours.",
    "Resolution time distribution is positively skewed, with a long right tail.",
    "The IQR method identified 15,004 potential upper outliers.",
    "The highest recorded hourly complaint volume occurs at 20:00."
]

for i, finding in enumerate(findings, 1):
    st.write(f"**{i}.** {finding}")

st.divider()

st.header("3. Important Analytical Observations")

st.write("""
- Complaint volumes vary across agencies, boroughs and complaint categories.
- Resolution times differ considerably between complaint categories and agencies.
- A small number of requests have extremely long resolution durations.
- Geographic analysis uses only records with valid latitude and longitude.
- Closure status indicates administrative closure, not necessarily citizen satisfaction.
""")

st.divider()

st.header("4. Project Limitations")

limitations = [
    "The dataset is an approximately 100,000-record sample, not the complete NYC 311 population.",
    "Monthly extraction was stratified to obtain approximately equal records per month. Therefore, monthly sample counts must not be interpreted as actual citywide monthly demand.",
    "Some records contain missing dates, borough values or geographic coordinates.",
    "Resolution-time analysis is limited to records with valid resolution durations.",
    "Extreme resolution times can influence averages and statistical distributions.",
    "The 72-hour threshold is a project-defined analytical indicator, not an official NYC service-level agreement.",
    "A CLOSED status does not prove that the citizen's complaint was fully resolved or that the citizen was satisfied."
]

for limitation in limitations:
    st.markdown(f"- {limitation}")

st.divider()

st.header("5. Conclusion")

st.write("""
Urban Pulse demonstrates how NYC 311 service request data can be
cleaned, stored, analysed and presented through an interactive dashboard.

The project identifies complaint patterns, agency workload,
borough-wise distribution, resolution performance, statistical outliers
and categories that may require additional attention.

The dashboard supports data-driven understanding of citizen complaints.
The findings should be interpreted within the limitations of the
sampled dataset and available source information.
""")

st.success("Project findings and limitations loaded successfully.")
