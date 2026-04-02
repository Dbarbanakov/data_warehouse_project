"""
==============================================
Create Database and Schemas
==============================================

Script Purpose:
    This script checks if the datase exists - 'DataWarehouse',
    if it does, it drops the database,
    else creates a new database.
    Additionally the script sets three schemas -
    'bronze', 'silver', 'gold'.

WARNING:
    Running the script will erase the database and all it's data, proceed with caution.
"""

from psycopg import connect
from psycopg.sql import SQL, Identifier
from utils.utils import get_conn_params, DB_NAME


# 1️⃣ Connect to admin database (postgres) with autocommit
non_transactional_connection = connect(**get_conn_params("postgres"))
non_transactional_connection.autocommit = True
# with connect(**get_conn_params()) as connection:
#     connection.autocommit = True
with non_transactional_connection.cursor() as cursor:

    # Check if database exists
    cursor.execute(
        f"SELECT 1 FROM pg_database WHERE datname = '{DB_NAME}';")
    exists = cursor.fetchone() is not None

    if exists:
        cursor.execute(SQL("DROP DATABASE {} WITH (FORCE);").format(
            Identifier(DB_NAME)))
        print(f"✅ Database '{DB_NAME}' dropped.")

    # Create fresh database
    cursor.execute(SQL("CREATE DATABASE {};").format(Identifier(DB_NAME)))
    print(f"✅ Database '{DB_NAME}' created.")


# 2️⃣ Connect to the new database
with connect(**get_conn_params()) as connection:
    with connection.cursor() as cursor:
        print(f"✅ Connected to database '{DB_NAME}'.")

        # 3️⃣ Create schemas
        for schema in ("bronze", "silver", "gold"):
            cursor.execute(SQL("CREATE SCHEMA {};").format(Identifier(schema)))
            print(f"✅ Schema '{schema}' created.")


print("🎉 Database setup completed successfully!")
