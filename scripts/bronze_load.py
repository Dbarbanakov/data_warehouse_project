from utils.utils import get_conn_params
from ddl.ddl import create_tables
from ddl.tables import TABLES_BRONZE
from ddl.bronze_filepaths import get_file_paths
from loads.bronze import bronze_load


params = get_conn_params()
schema = 'bronze'
file_paths = get_file_paths()


create_tables(schema, TABLES_BRONZE, **params)
print("🎉 All tables created successfully!\n")

bronze_load(TABLES_BRONZE, file_paths, **params)
print("🎉 Data loading completed successfully!")
