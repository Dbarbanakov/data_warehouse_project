import os
from dotenv import load_dotenv


load_dotenv()
user, password = os.getenv("PGUSER"), os.getenv("PGPASSWORD")

DB_NAME = "data_warehouse"


def get_conn_params(database=DB_NAME):
    return {
        "host": "localhost",
        "port": 5432,
        "dbname": database,
        "user": user,
        "password": password,
    }
