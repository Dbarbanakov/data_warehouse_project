from utils.utils import get_conn_params
from ddl.ddl import create_tables
from ddl.tables import TABLES_SILVER
from ddl.silver_scripts import SCRIPTS
from loads.silver import silver_load


params = get_conn_params()
schema = 'silver'

create_tables(schema, TABLES_SILVER, **params)
print("🎉 All tables created successfully!\n")

silver_load(TABLES_SILVER, SCRIPTS, **params)
print("🎉 Data loading completed successfully!")
