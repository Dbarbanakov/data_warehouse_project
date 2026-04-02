"""
    ===============================================================================
    Python Script: Create Tables in the selected Schema. (DDL Script)
    ===============================================================================
    Script Purpose:
        This script creates tables in the selected schema, dropping them 
        if they already exist.
        Run this script to re-define the DDL structure of the selected Schema's Tables.
    ===============================================================================
"""

from psycopg.sql import SQL, Identifier
from psycopg import connect


def get_column_sql(table):
    columns = [
        SQL("{} {}").format(
            Identifier(col_name),
            SQL(col_def),
        )
        for col_name, col_def in table.items()
    ]

    return SQL(", ").join(columns)


def create_tables(schema, tables, **params):
    with connect(**params) as connection:
        with connection.cursor() as cursor:

            for table in tables.keys():
                cursor.execute(
                    SQL("DROP TABLE IF EXISTS {}.{};").format(Identifier(schema),
                                                              Identifier(table))
                )
                print(f"✅ Table '{schema}.{table}' dropped.")

                columns = get_column_sql(tables[table])
                cursor.execute(
                    SQL("CREATE TABLE {}.{} ({});").format(Identifier(schema),
                                                           Identifier(table),
                                                           columns,
                                                           )
                )
                print(f"✅ Table '{schema}.{table}' created.\n")
