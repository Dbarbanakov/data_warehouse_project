"""
    Docs placeholder.
"""


from psycopg.sql import SQL, Identifier
from psycopg import connect


def get_column_sql(cols):

    columns = [
        SQL("{}").format(Identifier(col_name))
        for col_name in cols.keys()
        if col_name != "dwh_create_date"
    ]

    return SQL(", ").join(columns)


def silver_load(tables, scripts, **params):
    with connect(**params) as connection:
        with connection.cursor() as cursor:

            for table in tables.keys():
                cols = get_column_sql(tables[table])
                script = scripts.get(table)

                # 1. TRUNCATE table.
                cursor.execute(
                    SQL("TRUNCATE TABLE silver.{};").format(Identifier(table)),
                )
                print(f"✅ Table 'silver.{table}' truncated.")

                # 2. Run Script to transform and load data from bronze to silver.
                if script:
                    cursor.execute(
                        SQL("INSERT INTO silver.{} ({}) {}").format(
                            Identifier(table), cols, SQL(script)
                        ),
                    )
                    print(f"✅ Data loaded into table 'silver.{table}'.")
