
from database.sql_connection import get_engine

engine = get_engine()

try:

    with engine.connect() as connection:

        result = connection.exec_driver_sql(
            "SELECT DB_NAME()"
        )

        print("SQL Server connection successful!")
        print("Database:", result.scalar())

finally:

    engine.dispose()

    print("Engine disposed.")
