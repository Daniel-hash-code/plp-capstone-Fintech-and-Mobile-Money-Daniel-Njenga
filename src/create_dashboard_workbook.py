from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parents[1]
EXPORT_DIR = PROJECT_DIR / "data" / "dashboard_exports"

files = {
    "Executive_KPIs": "executive_kpis.csv",
    "Acquisition": "channel_performance.csv",
    "Products": "product_performance.csv",
    "Counties": "county_performance.csv",
    "Monthly_Activity": "monthly_activity.csv",
    "RFM_Segments": "rfm_segments.csv",
    "Cohort_Retention": "cohort_retention.csv",
    "AB_Experiment": "experiment_results.csv",
}

output_file = EXPORT_DIR / "pesapap_dashboard_data.xlsx"

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    for sheet_name, filename in files.items():
        file_path = EXPORT_DIR / filename
        df = pd.read_csv(file_path)

        df.to_excel(
            writer,
            sheet_name=sheet_name,
            index=False
        )

        print(f"{sheet_name}: {len(df)} rows exported")

print("\nDashboard workbook created successfully:")
print(output_file)
