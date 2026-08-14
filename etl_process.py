from database.db import get_connection
from sql.queries import SOURCE_DATA, CLEAR_TARGET, LOAD_TARGET
from utilities.logger import logger


def load_data():

    logger.info("ETL Load Started")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(SOURCE_DATA)
    data = cursor.fetchall()

    logger.info(f"Source Records Read : {len(data)}")

    cursor.execute(CLEAR_TARGET)

    cursor.executemany(LOAD_TARGET, data)

    conn.commit()

    logger.info(f"{len(data)} records loaded into target table")

    print(f"✅ {len(data)} records loaded successfully.")

    cursor.close()
    conn.close()

    logger.info("ETL Load Completed")