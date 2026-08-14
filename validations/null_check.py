from sql.queries import SOURCE_TABLE
from database.db import get_connection
from utilities.logger import logger


def validate_nulls():

    conn = get_connection()
    cursor = conn.cursor()

    columns = [
        "emp_id",
        "emp_name",
        "department",
        "salary",
        "joining_date"
    ]

    print("\n========== NULL CHECK VALIDATION ==========")

    total_nulls = 0

    for column in columns:

        query = f"""
        SELECT COUNT(*)
        FROM {SOURCE_TABLE}
        WHERE {column} IS NULL;
        """

        cursor.execute(query)
        null_count = cursor.fetchone()[0]

        if null_count == 0:
            print(f"{column:<15} : PASS")
        else:
            print(f"{column:<15} : FAIL ({null_count} NULL values)")

        total_nulls += null_count

    if total_nulls == 0:
        status = "PASS"
        remarks = "No NULL values found"
        print("\n✅ OVERALL RESULT : PASS")
        logger.info("Null Check Validation : PASS")
    else:
        status = "FAIL"
        remarks = f"{total_nulls} NULL values found"
        print("\n❌ OVERALL RESULT : FAIL")
        logger.error("Null Check Validation : FAIL")

    cursor.close()
    conn.close()

    return {
        "Validation": "NULL Check",
        "Status": status,
        "Expected": 0,
        "Actual": total_nulls,
        "Remarks": remarks
    }