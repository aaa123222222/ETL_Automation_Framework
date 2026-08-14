from database.db import get_connection
from sql.queries import SOURCE_TABLE, TARGET_TABLE
from utilities.logger import logger


def validate_data_comparison():

    conn = get_connection()
    cursor = conn.cursor()

    print("\n========== DATA COMPARISON VALIDATION ==========")

    # Get source data
    source_query = f"""
    SELECT emp_id,
           emp_name,
           department,
           salary,
           joining_date
    FROM {SOURCE_TABLE}
    ORDER BY emp_id;
    """

    # Get target data
    target_query = f"""
    SELECT emp_id,
           emp_name,
           department,
           salary,
           joining_date
    FROM {TARGET_TABLE}
    ORDER BY emp_id;
    """

    cursor.execute(source_query)
    source_data = cursor.fetchall()

    cursor.execute(target_query)
    target_data = cursor.fetchall()

    # Compare source and target
    if source_data == target_data:

        print("✅ Source and Target Data Matched")
        print("✅ RESULT : PASS")

        logger.info("Data Comparison Validation : PASS")

        status = "PASS"
        remarks = "Source and Target data matched"
        mismatch_count = 0

    else:

        print("❌ Source and Target Data Mismatch Found")
        print("❌ RESULT : FAIL")

        logger.error("Data Comparison Validation : FAIL")

        status = "FAIL"

        # Compare individual records
        mismatch_count = 0

        for source_record, target_record in zip(
            source_data,
            target_data
        ):

            if source_record != target_record:

                mismatch_count += 1

                print("\nMismatch Found:")
                print(f"Source : {source_record}")
                print(f"Target : {target_record}")

        remarks = f"{mismatch_count} record(s) mismatched"

    cursor.close()
    conn.close()

    return {
        "Validation": "Data Comparison",
        "Status": status,
        "Expected": len(source_data),
        "Actual": len(target_data),
        "Remarks": remarks
    }