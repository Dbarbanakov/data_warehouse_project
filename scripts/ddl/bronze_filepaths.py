from pathlib import Path

script_directory = Path(__file__).resolve().parent
BASE_PATH = script_directory.parent.parent / "datasets"

# FILEPATHS = {
#     "crm_cust_info": BASE_PATH / "source_crm" / "cust_info.csv",
#     "crm_prd_info": BASE_PATH / "source_crm" / "prd_info.csv",
#     "crm_sales_details": BASE_PATH / "source_crm" / "sales_details.csv",
#     "erp_cust_az12": BASE_PATH / "source_erp" / "CUST_AZ12.csv",
#     "erp_loc_a101": BASE_PATH / "source_erp" / "LOC_A101.csv",
#     "erp_px_cat_g1v2": BASE_PATH / "source_erp" / "PX_CAT_G1V2.csv",
# }


def get_file_paths(dir=BASE_PATH):
    file_paths = {}

    for file in dir.glob('**/*.csv'):
        file_name = str(file).split('/')[-1].lower().replace('.csv', '')
        source_system = str(file).split('/')[-2].replace('source_', '')
        table_name = source_system + '_' + file_name
        file_paths[table_name] = file

    return file_paths
