"""
    Docs placeholder.
"""

from psycopg import connect
from psycopg.sql import SQL, Identifier


def bronze_load(tables, filepaths, **params):
    with connect(**params) as connection:
        with connection.cursor() as cursor:

            for table in tables.keys():
                csv_path = filepaths.get(table)

                # 1. TRUNCATE table.
                cursor.execute(
                    SQL("TRUNCATE TABLE bronze.{};").format(Identifier(table)),
                )
                print(f"✅ Table 'bronze.{table}' truncated.")

                # 2. CLIENT-SIDE COPY: Python reads and streams file to database.
                with open(csv_path, "rb") as f:
                    with cursor.copy(
                        SQL(
                            "COPY bronze.{} FROM STDIN WITH (FORMAT csv, HEADER true, DELIMITER ',', NULL '')"
                        ).format(Identifier(table))
                    ) as copy:
                        copy.write(f.read())
                print(f"✅ Data loaded into table 'bronze.{table}'.")

                # 3. Check row count.
                cursor.execute(
                    SQL("SELECT COUNT(*) FROM bronze.{};").format(Identifier(table))
                )

                result = cursor.fetchone()
                print(f"✅ Rows loaded into {table}: {result[0]}")
                print("✅ --------------")
