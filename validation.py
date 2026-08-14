from database.db import get_connection
from sql.queries import SOURCE_COUNT, TARGET_COUNT, SOURCE_DATA, TARGET_DATA


# ------------------------------------------
# ROW COUNT VALIDATION
# ------------------------------------------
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
        print("✅ RESULT : PASS")
    else:
        print("❌ RESULT : FAIL")

    cursor.close()
    conn.close()


# ------------------------------------------
# NULL CHECK VALIDATION
# ------------------------------------------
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

    overall_status = True

    for column in columns:

        query = f"""
        SELECT COUNT(*)
        FROM source_employee
        WHERE {column} IS NULL;
        """

        cursor.execute(query)

        null_count = cursor.fetchone()[0]

        if null_count == 0:
            print(f"{column:<15} : PASS")
        else:
            print(f"{column:<15} : FAIL ({null_count} NULL values)")
            overall_status = False

    if overall_status:
        print("\n✅ OVERALL RESULT : PASS")
    else:
        print("\n❌ OVERALL RESULT : FAIL")

    cursor.close()
    conn.close()


# ------------------------------------------
# DUPLICATE CHECK
# ------------------------------------------
def validate_duplicates():

    conn = get_connection()
    cursor = conn.cursor()

    print("\n========== DUPLICATE CHECK ==========")

    query = """
    SELECT emp_id, COUNT(*)
    FROM source_employee
    GROUP BY emp_id
    HAVING COUNT(*) > 1;
    """

    cursor.execute(query)

    duplicates = cursor.fetchall()

    if len(duplicates) == 0:
        print("✅ No Duplicate Records Found")
        print("\n✅ OVERALL RESULT : PASS")
    else:
        print("❌ Duplicate Records Found")

        for row in duplicates:
            print(f"Employee ID : {row[0]}  Count : {row[1]}")

    cursor.close()
    conn.close()


# ------------------------------------------
# SOURCE vs TARGET DATA COMPARISON
# ------------------------------------------
def validate_data_compare():

    conn = get_connection()
    cursor = conn.cursor()

    print("\n========== SOURCE vs TARGET COMPARISON ==========")

    cursor.execute(SOURCE_DATA)
    source = cursor.fetchall()

    cursor.execute(TARGET_DATA)
    target = cursor.fetchall()

    if source == target:
        print("✅ Source and Target Data Match")
        print("\n✅ OVERALL RESULT : PASS")
    else:
        print("❌ Data Mismatch Found")
        print("\n❌ OVERALL RESULT : FAIL")

    cursor.close()
    conn.close()


# ------------------------------------------
# RUN ALL VALIDATIONS
# ------------------------------------------
def run_all_validations():

    print("\n==============================")
    print("RUNNING ALL VALIDATIONS")
    print("==============================")

    validate_row_count()
    validate_nulls()
    validate_duplicates()
    validate_data_compare()