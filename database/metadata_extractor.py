
import pyodbc
import pandas as pd

# 1. Database connection
server = r"MSI\SQLEXPRESS"
database = "sqlbi-dax"
driver = "ODBC Driver 17 for SQL Server"

connection_string = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
)

connection = pyodbc.connect(connection_string)

# 2. Extract all table names
table_query = """
SELECT
    TABLE_SCHEMA,
    TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE = 'BASE TABLE'
ORDER BY TABLE_SCHEMA, TABLE_NAME
"""

tables_df = pd.read_sql(table_query, connection)

# 3. Extract all column information
column_query = """
SELECT
    TABLE_SCHEMA,
    TABLE_NAME,
    COLUMN_NAME,
    DATA_TYPE,
    IS_NULLABLE,
    ORDINAL_POSITION
FROM INFORMATION_SCHEMA.COLUMNS
ORDER BY TABLE_SCHEMA, TABLE_NAME, ORDINAL_POSITION
"""

columns_df = pd.read_sql(column_query, connection)

# 4. Extract primary keys
primary_key_query = """
SELECT
    TABLE_SCHEMA,
    TABLE_NAME,
    COLUMN_NAME,
    CONSTRAINT_NAME
FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE
WHERE OBJECTPROPERTY(
    OBJECT_ID(CONSTRAINT_SCHEMA + '.' + CONSTRAINT_NAME),
    'IsPrimaryKey'
) = 1
ORDER BY TABLE_NAME
"""

primary_keys_df = pd.read_sql(
    primary_key_query, connection
)

# 5. Display results
print("\n========== TABLES ==========")
print(tables_df.to_string(index=False))

print("\n========== COLUMNS ==========")
print(columns_df.to_string(index=False))

print("\n========== PRIMARY KEYS ==========")
print(primary_keys_df.to_string(index=False))

# 6. Export results
tables_df.to_csv("database_tables.csv", index=False)
columns_df.to_csv("database_columns.csv", index=False)
primary_keys_df.to_csv("database_primary_keys.csv", index=False)

connection.close()

print("\nMetadata extraction completed!")
