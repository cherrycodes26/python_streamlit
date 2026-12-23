
from pathlib import Path
import pandas as pd
from sqlalchemy import text


def execute_sql_file(
    engine,
    sql_file,
    params=None
):

    """
    Read and execute a SQL file.

    Returns a Pandas DataFrame. 
    """

    project_root = Path(__file__).resolve().parents[1]

    file_path = project_root / sql_file

    if not file_path.is_file():
        raise FileNotFoundError(
            f"SQL file not found: {file_path}"
        )

    query = file_path.read_text(encoding="utf-8")

    with engine.connect() as connection:

        df = pd.read_sql_query(
            text(query),
            connection,
            params=params
        )

    return df
