from database.db import get_connection
from utilities.logger import logger
from sql.queries import SOURCE_TABLE


def validate_duplicates():

    conn = get_connection()
    cursor = conn.cursor()

    print("\n========== DUPLICATE CHECK VALIDATION ==========")

    query = f"""
    SELECT emp_id,
       COUNT(*) AS duplicate_count
    FROM {SOURCE_TABLE}
    GROUP BY emp_id
    HAVING COUNT(*) > 1;
    """

    cursor.execute(query)

    duplicates = cursor.fetchall()

    duplicate_count = len(duplicates)

    if duplicate_count == 0:

        status = "PASS"
        remarks = "No duplicates found"

        print("✅ No Duplicate Records Found")
        print("✅ RESULT : PASS")

        logger.info("Duplicate Validation : PASS")

    else:

        status = "FAIL"
        remarks = f"{duplicate_count} duplicate keys found"

        print("❌ Duplicate Records Found")

        for record in duplicates:
            print(
                f"Employee ID : {record[0]} | "
                f"Count : {record[1]}"
            )

        print("❌ RESULT : FAIL")

        logger.error("Duplicate Validation : FAIL")

    cursor.close()
    conn.close()

    return {
        "Validation": "Duplicate Check",
        "Status": status,
        "Expected": 0,
        "Actual": duplicate_count,
        "Remarks": remarks
    }