"""Generate reproducible synthetic PesaPap case-study data."""
from pathlib import Path
import numpy as np
import pandas as pd

SEED = 20261210
ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

def main():
    rng = np.random.default_rng(SEED)
    n_users, n_txns = 5000, 20000
    start = pd.Timestamp("2025-01-01")
    end = pd.Timestamp("2026-06-30")

    counties = ["Nairobi", "Kiambu", "Nakuru", "Mombasa", "Kisumu", "Uasin Gishu",
                "Nyeri", "Machakos", "Kakamega", "Meru"]
    channels = ["Social Media", "Referral", "Agent", "Paid Search", "Organic"]
    users = pd.DataFrame({
        "user_id": [f"PPU{i:05d}" for i in range(1, n_users + 1)],
        "signup_date": pd.to_datetime(rng.integers(start.value // 10**9, end.value // 10**9,
                                                    n_users), unit="s").date.astype(str),
        "county": rng.choice(counties, n_users, p=[.24,.13,.11,.10,.09,.08,.07,.07,.06,.05]),
        "acquisition_channel": rng.choice(channels, n_users, p=[.27,.22,.20,.16,.15])
    })
    signup = pd.to_datetime(users["signup_date"])
    user_idx = rng.integers(0, n_users, n_txns)
    # Most transactions occur after signup; a small intentional temporal anomaly is introduced.
    txn_dates = []
    for idx in user_idx:
        s = pd.Timestamp(signup.iloc[idx])
        if rng.random() < 0.025:
            d = s - pd.Timedelta(days=int(rng.integers(1, 20)))
        else:
            latest = max(s, end)
            span = max(1, (end - s).days + 1)
            d = s + pd.Timedelta(days=int(rng.integers(0, span)))
        txn_dates.append(d.date().isoformat())
    products = ["P2P Transfer", "Merchant Payment", "Airtime", "Bill Payment", "Cash In/Out"]
    product = rng.choice(products, n_txns, p=[.34,.24,.17,.15,.10])
    amounts = np.round(np.clip(rng.lognormal(mean=6.0, sigma=.85, size=n_txns), 20, 100000), 2)
    txns = pd.DataFrame({
        "txn_id": [f"PPT{i:06d}" for i in range(1, n_txns + 1)],
        "user_id": users["user_id"].to_numpy()[user_idx],
        "txn_date": txn_dates,
        "product": product,
        "amount_kes": amounts
    })
    # Introduce a few controlled quality defects for the cleaning practical.
    if len(txns) > 100:
        txns.loc[3, "amount_kes"] = np.nan
        txns.loc[7, "amount_kes"] = -50
        txns = pd.concat([txns, txns.iloc[[10]]], ignore_index=True)

    # Balanced randomised test; B has a modestly higher simulated conversion probability.
    groups = rng.choice(["A", "B"], n_users, p=[.5,.5])
    probs = np.where(groups == "A", .105, .135)
    converted = rng.binomial(1, probs)
    experiment = pd.DataFrame({"user_id": users["user_id"], "test_group": groups,
                               "converted": converted})

    users.to_csv(RAW / "users.csv", index=False)
    txns.to_csv(RAW / "transactions.csv", index=False)
    experiment.to_csv(RAW / "experiment.csv", index=False)
    print(f"Generated users={len(users):,}, transactions={len(txns):,} (+ controlled defects), experiment={len(experiment):,}")
    print(f"Raw files saved in {RAW}")

if __name__ == "__main__":
    main()
