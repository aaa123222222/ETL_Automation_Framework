import pandas as pd
from datetime import datetime


def generate_report(results):

    # Convert results into a DataFrame
    df = pd.DataFrame(results)

    # Create timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Create report filename
    filename = f"reports/ETL_Test_Report_{timestamp}.xlsx"

    # Write to Excel
    df.to_excel(
        filename,
        index=False,
        sheet_name="ETL Results"
    )

    print(f"Report generated successfully: {filename}")

    return filename