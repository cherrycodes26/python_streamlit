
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
    fk.name AS ForeignKeyName,

    OBJECT_SCHEMA_NAME(
        fk.parent_object_id
    ) AS ReferencingSchema,

    OBJECT_NAME(
        fk.parent_object_id
    ) AS ReferencingTable,

    COL_NAME(
        fkc.parent_object_id,
        fkc.parent_column_id
    ) AS ForeignKeyColumn,

    OBJECT_SCHEMA_NAME(
        fk.referenced_object_id
    ) AS ReferencedSchema,

    OBJECT_NAME(
        fk.referenced_object_id
    ) AS ReferencedTable,

    COL_NAME(
        fkc.referenced_object_id,
        fkc.referenced_column_id
    ) AS PrimaryKeyColumn

FROM sys.foreign_keys fk

INNER JOIN sys.foreign_key_columns fkc
    ON fk.object_id = fkc.constraint_object_id

ORDER BY
    ReferencingTable,
    ForeignKeyName;
"""

relationships_df = pd.read_sql(query, connection)

print("\n========== FOREIGN KEY RELATIONSHIPS ==========")

print(relationships_df.to_string(index=False))

relationships_df.to_csv(
    "database_relationships.csv",
    index=False
)

print("\nTotal foreign key relationships:",
      len(relationships_df))

connection.close()
