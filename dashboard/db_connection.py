
import pymysql
import pandas as pd
import streamlit as st
import certifi


def get_connection():
    try:
        connection = pymysql.connect(
            host=st.secrets["tidb"]["host"],
            port=int(st.secrets["tidb"]["port"]),
            user=st.secrets["tidb"]["user"],
            password=st.secrets["tidb"]["password"],
            database=st.secrets["tidb"]["database"],
            charset="utf8mb4",
            ssl_ca=certifi.where(),
            ssl_verify_cert=True,
            ssl_verify_identity=True,
            connect_timeout=30,
            read_timeout=120
        )
        return connection

    except Exception as error:
        st.error(f"TiDB Connection Error: {error}")
        return None


def load_data():
    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    try:
        df = pd.read_sql("SELECT * FROM service_requests", connection)
        return df

    except Exception as error:
        st.error(f"Data Loading Error: {error}")
        return pd.DataFrame()

    finally:
        connection.close()
