from database.db import get_connection
from sql.queries import SOURCE_COUNT, TARGET_COUNT
from utilities.logger import logger


def validate_row_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(SOURCE_COUNT)
    source_count = cursor.fetchone()[0]

    cursor.execute(TARGET_COUNT)
    target_count = cursor.fetchone()[0]

    print("\n========== ROW COUNT VALIDATION ==========")
    print(f"Source Row Count : {source_count}")
    print(f"Target Row Count : {target_count}")

    if source_count == target_count:
        status = "PASS"
        remarks = "Source and Target counts matched"
        print("✅ RESULT : PASS")
        logger.info("Row Count Validation : PASS")
    else:
        status = "FAIL"
        remarks = "Source and Target counts did not match"
        print("❌ RESULT : FAIL")
        logger.error("Row Count Validation : FAIL")

    cursor.close()
    conn.close()

    return {
        "Validation": "Row Count",
        "Status": status,
        "Expected": source_count,
        "Actual": target_count,
        "Remarks": remarks
    }