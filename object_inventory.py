
import pyodbc
import pandas as pd

server = r"MSI\SQLEXPRESS"
database = "sqlbi-dax"

connection_string = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
)

connection = pyodbc.connect(connection_string)

query = """
SELECT
    s.name AS SchemaName,
    o.name AS ObjectName,
    o.type AS ObjectType,
    o.type_desc AS ObjectDescription
FROM sys.objects o
INNER JOIN sys.schemas s
    ON o.schema_id = s.schema_id
WHERE o.type IN ('U', 'V')
ORDER BY s.name, o.type_desc, o.name;
"""

objects_df = pd.read_sql(query, connection)

print(objects_df.to_string(index=False))

objects_df.to_csv(
    "database_object_inventory.csv",
    index=False
)

connection.close()

print("\nObject inventory extracted!")
