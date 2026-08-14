import configparser


# ------------------------------------------
# READ CONFIGURATION
# ------------------------------------------

config = configparser.ConfigParser()
config.read("config/config.ini")


SOURCE_TABLE = config["ETL"]["source_table"]
TARGET_TABLE = config["ETL"]["target_table"]


# ------------------------------------------
# ROW COUNT QUERIES
# ------------------------------------------

SOURCE_COUNT = f"""
SELECT COUNT(*)
FROM {SOURCE_TABLE};
"""

TARGET_COUNT = f"""
SELECT COUNT(*)
FROM {TARGET_TABLE};
"""


# ------------------------------------------
# SOURCE DATA
# ------------------------------------------

SOURCE_DATA = f"""
SELECT *
FROM {SOURCE_TABLE};
"""


# ------------------------------------------
# CLEAR TARGET
# ------------------------------------------

CLEAR_TARGET = f"""
DELETE FROM {TARGET_TABLE};
"""


# ------------------------------------------
# LOAD TARGET
# ------------------------------------------

LOAD_TARGET = f"""
INSERT INTO {TARGET_TABLE}
(emp_id, emp_name, department, salary, joining_date)
VALUES (%s, %s, %s, %s, %s);
"""