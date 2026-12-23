
from sqlalchemy import create_engine
from sqlalchemy.engine import URL


def get_engine():

    server = r"MSI\SQLEXPRESS"
    database = "sqlbi-dax"
    driver = "ODBC Driver 17 for SQL Server"

    connection_string = (
        f"DRIVER={{{driver}}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )

    connection_url = URL.create(
        "mssql+pyodbc",
        query={
            "odbc_connect": connection_string
        }
    )

    engine = create_engine(
        connection_url,
        pool_pre_ping=True
    )

    return engine
