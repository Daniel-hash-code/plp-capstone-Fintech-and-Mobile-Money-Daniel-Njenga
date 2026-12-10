"""Reusable cleaning functions for the PesaPap synthetic dataset."""
import pandas as pd

def clean_tables(users, transactions, experiment):
    """Return (clean_users, clean_transactions, clean_experiment, cleaning_log)."""
    log = []

    def record(table, issue, before, after, action):
        log.append({"table": table, "quality_dimension": issue, "rows_before": int(before),
                    "rows_after": int(after), "rows_affected": int(before-after), "action": action})

    u = users.copy()
    before = len(u)
    u["signup_date"] = pd.to_datetime(u["signup_date"], errors="coerce")
    u = u.dropna(subset=["user_id", "signup_date", "county", "acquisition_channel"])
    u = u.drop_duplicates(subset=["user_id"])
    record("users", "Completeness / validity / uniqueness", before, len(u),
           "Parse dates; remove incomplete records and duplicate user keys.")

    t = transactions.copy()
    before = len(t)
    t["txn_date"] = pd.to_datetime(t["txn_date"], errors="coerce")
    t["amount_kes"] = pd.to_numeric(t["amount_kes"], errors="coerce")
    t = t.dropna(subset=["txn_id", "user_id", "txn_date", "product", "amount_kes"])
    t = t.drop_duplicates(subset=["txn_id"])
    t = t[t["amount_kes"] > 0]
    record("transactions", "Completeness / validity / uniqueness", before, len(t),
           "Parse dates and amounts; remove missing, duplicate IDs and non-positive amounts.")

    before = len(t)
    t = t[t["user_id"].isin(u["user_id"])]
    record("transactions", "Referential consistency", before, len(t),
           "Keep only transactions linked to a known user.")

    before = len(t)
    signup_map = u.set_index("user_id")["signup_date"]
    t = t[t.apply(lambda r: r["txn_date"] >= signup_map.get(r["user_id"], pd.Timestamp.max), axis=1)]
    record("transactions", "Temporal consistency / accuracy", before, len(t),
           "Exclude transactions dated before the associated user's signup date.")

    e = experiment.copy()
    before = len(e)
    e["converted"] = pd.to_numeric(e["converted"], errors="coerce")
    e = e.dropna(subset=["user_id", "test_group", "converted"])
    e = e[e["test_group"].isin(["A", "B"]) & e["converted"].isin([0, 1])]
    e = e.drop_duplicates(subset=["user_id"])
    e = e[e["user_id"].isin(u["user_id"])]
    e["converted"] = e["converted"].astype(int)
    record("experiment", "Completeness / validity / uniqueness / consistency", before, len(e),
           "Validate group and binary outcome, deduplicate users, and enforce user linkage.")

    return u, t, e, pd.DataFrame(log)
