from etl_process import load_data

from validations.row_count import validate_row_count
from validations.null_check import validate_nulls
from validations.duplicate_check import validate_duplicates
from validations.data_comparison import validate_data_comparison

from utilities.excel_report import generate_report
from utilities.logger import logger


print("=" * 45)
print("      ETL AUTOMATION FRAMEWORK")
print("=" * 45)

logger.info("=" * 60)
logger.info("ETL AUTOMATION FRAMEWORK STARTED")


# ==========================================
# STEP 1: LOAD DATA
# ==========================================

print("\nStep 1: Loading Data...")

load_data()


# ==========================================
# STEP 2: RUN VALIDATIONS
# ==========================================

print("\nStep 2: Running Validations...")

results = []

row_count_result = validate_row_count()
results.append(row_count_result)

null_result = validate_nulls()
results.append(null_result)

duplicate_result = validate_duplicates()
results.append(duplicate_result)

data_comparison_result = validate_data_comparison()
results.append(data_comparison_result)


# ==========================================
# STEP 3: GENERATE EXCEL REPORT
# ==========================================

print("\nStep 3: Generating Excel Report...")

generate_report(results)


# ==========================================
# COMPLETED
# ==========================================

logger.info("ETL AUTOMATION FRAMEWORK COMPLETED")

print("\n🎉 ETL Execution Completed")