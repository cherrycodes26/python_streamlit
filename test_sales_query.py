
from database.sql_connection import get_engine
from database.query_executor import execute_sql_file

engine = get_engine()

try:

    df = execute_sql_file(
        engine,
        "sql/sales/sales_overview.sql"
    )

    print(df.to_string(index=False))

finally:

    engine.dispose()
    print("Engine disposed.")
