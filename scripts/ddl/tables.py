from copy import deepcopy

TABLES_BRONZE = {
    "crm_cust_info": {
        "cst_id": "INT",
        "cst_key": "VARCHAR(50)",
        "cst_firstname": "VARCHAR(50)",
        "cst_lastname": "VARCHAR(50)",
        "cst_marital_status": "VARCHAR(50)",
        "cst_gndr": "VARCHAR(50)",
        "cst_create_date": "DATE",
    },
    "crm_prd_info": {
        "prd_id": "INT",
        "prd_key": "VARCHAR(50)",
        "prd_nm": "VARCHAR(50)",
        "prd_cost": "INT",
        "prd_line": "VARCHAR(50)",
        "prd_start_dt": "DATE",
        "prd_end_dt": "DATE",
    },
    "crm_sales_details": {
        "sls_ord_num": "VARCHAR(50)",
        "sls_prd_key": "VARCHAR(50)",
        "sls_cust_id": "INT",
        "sls_order_dt": "INT",
        "sls_ship_dt": "INT",
        "sls_due_dt": "INT",
        "sls_sales": "INT",
        "sls_quantity": "INT",
        "sls_price": "INT",
    },
    "erp_cust_az12": {
        "cid": "VARCHAR(50)",
        "bdate": "DATE",
        "gen": "VARCHAR(10)",
    },
    "erp_loc_a101": {
        "cid": "VARCHAR(50)",
        "cntry": "VARCHAR(50)",
    },
    "erp_px_cat_g1v2": {
        "id": "VARCHAR(50)",
        "cat": "VARCHAR(50)",
        "subcat": "VARCHAR(50)",
        "maintenance": "VARCHAR(10)",
    },
}


modified = {
    # Modifying "crm_prd_info" table DDL Structure
    # by adding a new column.
    "crm_prd_info": {
        "prd_id": "INT",
        "cat_id": "VARCHAR(50)",  # Added a new column.
        "prd_key": "VARCHAR(50)",
        "prd_nm": "VARCHAR(50)",
        "prd_cost": "INT",
        "prd_line": "VARCHAR(50)",
        "prd_start_dt": "DATE",
        "prd_end_dt": "DATE",
    },
    # Modifying "crm_sales_details" table DDL Structure
    # by changing the data type of three columns to DATE.
    "crm_sales_details": {
        "sls_ord_num": "VARCHAR(50)",
        "sls_prd_key": "VARCHAR(50)",
        "sls_cust_id": "INT",
        "sls_order_dt": "DATE",  # Changed data type to a DATE.
        "sls_ship_dt": "DATE",  # Changed data type to a DATE.
        "sls_due_dt": "DATE",  # Changed data type to a DATE.
        "sls_sales": "INT",
        "sls_quantity": "INT",
        "sls_price": "INT",
    },
}

# Creating a deepcopy because we have a nested dictionaries
# and when we add a new column to the DDL Structure of the Silver layer,
# it will affect the DDL Structure of the Bronze layer as well.
TABLES_SILVER = deepcopy(TABLES_BRONZE)


for table in TABLES_SILVER.keys():
    if table in modified:
        TABLES_SILVER[table] = modified[table]

    # Adding a new column to each table showing when the table has been created.
    TABLES_SILVER[table].update(
        {"dwh_create_date": "TIMESTAMPTZ NOT NULL DEFAULT NOW()"})
