import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from scripts.utils.utils import get_conn_params
from psycopg.sql import SQL, Identifier
from psycopg import connect


params = get_conn_params()

# ====================================================================
# Checking 'silver.crm_cust_info'
# ====================================================================
# Check for NULLs or Duplicates in Primary Key
# Expectation: No Results
test1 = """SELECT 
    cst_id,
    COUNT(*) 
FROM silver.crm_cust_info
GROUP BY cst_id
HAVING COUNT(*) > 1 OR cst_id IS NULL;"""

# Check for Unwanted Spaces
# Expectation: No Results
test2 = """SELECT 
    cst_key 
FROM silver.crm_cust_info
WHERE cst_key != TRIM(cst_key);"""

# Data Standardization & Consistency
test3 = """SELECT DISTINCT 
    cst_marital_status 
FROM silver.crm_cust_info;"""

# ====================================================================
# Checking 'silver.crm_prd_info'
# ====================================================================
# Check for NULLs or Duplicates in Primary Key
# Expectation: No Results
test4 = """SELECT 
    prd_id,
    COUNT(*) 
FROM silver.crm_prd_info
GROUP BY prd_id
HAVING COUNT(*) > 1 OR prd_id IS NULL;"""

# Check for Unwanted Spaces
# Expectation: No Results
test5 = """SELECT 
    prd_nm 
FROM silver.crm_prd_info
WHERE prd_nm != TRIM(prd_nm);"""

# Check for NULLs or Negative Values in Cost
# Expectation: No Results
test6 = """SELECT 
    prd_cost 
FROM silver.crm_prd_info
WHERE prd_cost < 0 OR prd_cost IS NULL;"""

# Data Standardization & Consistency
test7 = """SELECT DISTINCT 
    prd_line 
FROM silver.crm_prd_info;"""

# Check for Invalid Date Orders (Start Date > End Date)
# Expectation: No Results
test8 = """SELECT 
    * 
FROM silver.crm_prd_info
WHERE prd_end_dt < prd_start_dt;"""

# ====================================================================
# Checking 'silver.crm_sales_details'
# ====================================================================
# Check for Invalid Dates
# Expectation: No Invalid Dates
test9 = """SELECT 
    NULLIF(sls_due_dt, 0) AS sls_due_dt 
FROM bronze.crm_sales_details
WHERE sls_due_dt <= 0 
    OR LENGTH(sls_due_dt::VARCHAR) != 8 
    OR sls_due_dt > 20500101 
    OR sls_due_dt < 19000101;"""

# Check for Invalid Date Orders (Order Date > Shipping/Due Dates)
# Expectation: No Results
test10 = """SELECT 
    * 
FROM silver.crm_sales_details
WHERE sls_order_dt > sls_ship_dt 
   OR sls_order_dt > sls_due_dt;"""

# Check Data Consistency: Sales = Quantity * Price
# Expectation: No Results
test11 = """SELECT DISTINCT 
    sls_sales,
    sls_quantity,
    sls_price 
FROM silver.crm_sales_details
WHERE sls_sales != sls_quantity * sls_price
   OR sls_sales IS NULL 
   OR sls_quantity IS NULL 
   OR sls_price IS NULL
   OR sls_sales <= 0 
   OR sls_quantity <= 0 
   OR sls_price <= 0
ORDER BY sls_sales, sls_quantity, sls_price;"""

# ====================================================================
# Checking 'silver.erp_cust_az12'
# ====================================================================
# Identify Out-of-Range Dates
# Expectation: Birthdates between 1924-01-01 and Today
test12 = """SELECT DISTINCT 
    bdate 
FROM silver.erp_cust_az12
WHERE bdate < '1924-01-01' 
   OR bdate > CURRENT_DATE;"""

# Data Standardization & Consistency
test13 = """SELECT DISTINCT 
    gen 
FROM silver.erp_cust_az12;"""

# ====================================================================
# Checking 'silver.erp_loc_a101'
# ====================================================================
# Data Standardization & Consistency
test14 = """SELECT DISTINCT 
    cntry 
FROM silver.erp_loc_a101
ORDER BY cntry;"""

# ====================================================================
# Checking 'silver.erp_px_cat_g1v2'
# ====================================================================
# Check for Unwanted Spaces
# Expectation: No Results
test15 = """SELECT 
    * 
FROM silver.erp_px_cat_g1v2
WHERE cat != TRIM(cat) 
   OR subcat != TRIM(subcat) 
   OR maintenance != TRIM(maintenance);"""

# Data Standardization & Consistency
test16 = """SELECT DISTINCT 
    maintenance 
FROM silver.erp_px_cat_g1v2;"""

with connect(**params) as connection:
    with connection.cursor() as cursor:
        for i in range(1,17):
            test = eval(f'test{i}')
            cursor.execute(SQL(test))
            print(cursor.fetchall())

