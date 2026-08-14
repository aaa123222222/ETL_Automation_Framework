import csv
import os
from datetime import datetime

REPORT_FILE = "reports/validation_report.csv"


def write_report(validation_name, status):

    # Create reports folder if it doesn't exist
    if not os.path.exists("reports"):
        os.makedirs("reports")

    file_exists = os.path.isfile(REPORT_FILE)

    with open(REPORT_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        # Write Header only once
        if not file_exists:
            writer.writerow([
                "Execution Time",
                "Validation",
                "Status"
            ])

        writer.writerow([
            datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            validation_name,
            status
        ])