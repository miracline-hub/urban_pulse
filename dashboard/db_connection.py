
import pymysql
import pandas as pd


def get_connection():
    try:
        connection = pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="urban_pulse_db",
            port=3306
        )
        return connection

    except pymysql.MySQLError as error:
        print(f"MySQL Connection Error: {error}")
        return None


def load_data():
    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    try:
        query = "SELECT * FROM service_requests"
        df = pd.read_sql(query, connection)
        return df

    finally:
        connection.close()
