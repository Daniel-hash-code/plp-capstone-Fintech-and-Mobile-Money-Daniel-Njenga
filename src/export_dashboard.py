from pathlib import Path
import sqlite3
import pandas as pd

# --------------------------------------------------
# PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[1]
DATABASE_PATH = PROJECT_DIR / "data" / "pesapap.sqlite"
EXPORT_DIR = PROJECT_DIR / "data" / "dashboard_exports"

EXPORT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# LOAD DATABASE TABLES
# --------------------------------------------------

with sqlite3.connect(DATABASE_PATH) as connection:
    users = pd.read_sql("SELECT * FROM users", connection)
    transactions = pd.read_sql("SELECT * FROM transactions", connection)
    experiment = pd.read_sql("SELECT * FROM experiment", connection)
    rfm = pd.read_sql("SELECT * FROM rfm", connection)

users["signup_date"] = pd.to_datetime(users["signup_date"])
transactions["txn_date"] = pd.to_datetime(transactions["txn_date"])

# --------------------------------------------------
# 1. EXECUTIVE KPI SCORECARD
# --------------------------------------------------

total_users = users["user_id"].nunique()
total_transactions = len(transactions)
transacting_users = transactions["user_id"].nunique()
total_value = transactions["amount_kes"].sum()

kpis = pd.DataFrame({
    "metric": [
        "Registered Users",
        "Valid Transactions",
        "Transacting Users",
        "Transacting User Rate (%)",
        "Total Transaction Value (KES)",
        "Average Transaction Value (KES)",
        "Transactions per Transacting User"
    ],
    "value": [
        total_users,
        total_transactions,
        transacting_users,
        round(transacting_users / total_users * 100, 2),
        round(total_value, 2),
        round(transactions["amount_kes"].mean(), 2),
        round(total_transactions / transacting_users, 2)
    ]
})

kpis.to_csv(EXPORT_DIR / "executive_kpis.csv", index=False)

# --------------------------------------------------
# 2. ACQUISITION CHANNEL PERFORMANCE
# --------------------------------------------------

activity = transactions.merge(
    users[["user_id", "county", "acquisition_channel"]],
    on="user_id",
    how="left"
)

channel = (
    activity.groupby("acquisition_channel")
    .agg(
        users=("user_id", "nunique"),
        transactions=("txn_id", "count"),
        transaction_value_kes=("amount_kes", "sum"),
        average_transaction_kes=("amount_kes", "mean")
    )
    .reset_index()
)

channel.to_csv(EXPORT_DIR / "channel_performance.csv", index=False)

# --------------------------------------------------
# 3. PRODUCT PERFORMANCE
# --------------------------------------------------

product = (
    transactions.groupby("product")
    .agg(
        transactions=("txn_id", "count"),
        transaction_value_kes=("amount_kes", "sum"),
        average_transaction_kes=("amount_kes", "mean"),
        transacting_users=("user_id", "nunique")
    )
    .reset_index()
)

product.to_csv(EXPORT_DIR / "product_performance.csv", index=False)

# --------------------------------------------------
# 4. COUNTY PERFORMANCE
# --------------------------------------------------

county = (
    activity.groupby("county")
    .agg(
        transacting_users=("user_id", "nunique"),
        transactions=("txn_id", "count"),
        transaction_value_kes=("amount_kes", "sum")
    )
    .reset_index()
    .sort_values("transaction_value_kes", ascending=False)
)

county.to_csv(EXPORT_DIR / "county_performance.csv", index=False)

# --------------------------------------------------
# 5. MONTHLY TRANSACTION ACTIVITY
# --------------------------------------------------

transactions["month"] = transactions["txn_date"].dt.to_period("M").astype(str)

monthly = (
    transactions.groupby("month")
    .agg(
        transactions=("txn_id", "count"),
        transaction_value_kes=("amount_kes", "sum"),
        transacting_users=("user_id", "nunique")
    )
    .reset_index()
    .sort_values("month")
)

monthly.to_csv(EXPORT_DIR / "monthly_activity.csv", index=False)

# --------------------------------------------------
# 6. RFM SEGMENT PERFORMANCE
# --------------------------------------------------

rfm_summary = (
    rfm.groupby("segment")
    .agg(
        customers=("user_id", "nunique"),
        transaction_value_kes=("monetary", "sum"),
        average_frequency=("frequency", "mean"),
        average_recency=("recency", "mean")
    )
    .reset_index()
)

rfm_summary.to_csv(EXPORT_DIR / "rfm_segments.csv", index=False)

# --------------------------------------------------
# 7. COHORT RETENTION
# Rebuild from cleaned users and transactions.
# --------------------------------------------------

users["cohort_month"] = (
    users["signup_date"].dt.to_period("M")
)

transactions["activity_month"] = (
    transactions["txn_date"].dt.to_period("M")
)

cohort_users = users[["user_id", "cohort_month"]].copy()

cohort_users["cohort_size"] = (
    cohort_users.groupby("cohort_month")["user_id"]
    .transform("nunique")
)

user_activity = transactions[
    ["user_id", "activity_month"]
].drop_duplicates()

cohort_activity = user_activity.merge(
    cohort_users,
    on="user_id",
    how="inner"
)

cohort_activity["months_since_signup"] = (
    (cohort_activity["activity_month"].dt.year
     - cohort_activity["cohort_month"].dt.year) * 12
    +
    (cohort_activity["activity_month"].dt.month
     - cohort_activity["cohort_month"].dt.month)
)

# Exclude activity before signup month.
cohort_activity = cohort_activity[
    cohort_activity["months_since_signup"] >= 0
]

retention = (
    cohort_activity.groupby(
        ["cohort_month", "months_since_signup"]
    )
    .agg(active_users=("user_id", "nunique"))
    .reset_index()
)

cohort_sizes = (
    cohort_users.groupby("cohort_month")
    .agg(cohort_size=("user_id", "nunique"))
    .reset_index()
)

retention = retention.merge(
    cohort_sizes,
    on="cohort_month",
    how="left"
)

retention["retention_rate_pct"] = (
    retention["active_users"] / retention["cohort_size"] * 100
).round(2)

retention["cohort_month"] = retention["cohort_month"].astype(str)

retention.to_csv(
    EXPORT_DIR / "cohort_retention.csv",
    index=False
)

# --------------------------------------------------
# 8. A/B EXPERIMENT RESULTS
# --------------------------------------------------

experiment_summary = (
    experiment.groupby("test_group")
    .agg(
        participants=("user_id", "nunique"),
        conversions=("converted", "sum"),
        conversion_rate=("converted", "mean")
    )
    .reset_index()
)

experiment_summary["conversion_rate_pct"] = (
    experiment_summary["conversion_rate"] * 100
).round(2)

experiment_summary.to_csv(
    EXPORT_DIR / "experiment_results.csv",
    index=False
)

# --------------------------------------------------
# 9. EXPORT SUMMARY
# --------------------------------------------------

print("\nDASHBOARD EXPORT COMPLETED")
print("=" * 50)

for file in sorted(EXPORT_DIR.glob("*.csv")):
    preview = pd.read_csv(file)
    print(f"{file.name}: {len(preview)} rows")

print("\nCohort retention preview:")
print(retention.head(10).to_string(index=False))

print("\nAll dashboard CSV files saved to:")
print(EXPORT_DIR)
