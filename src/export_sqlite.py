import sqlite3


def export_to_sqlite(df, database_path, table_name):
    """
    Export a DataFrame to a SQLite database table.
    """

    connection = sqlite3.connect(database_path)

    df.to_sql(
        table_name,
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()

    