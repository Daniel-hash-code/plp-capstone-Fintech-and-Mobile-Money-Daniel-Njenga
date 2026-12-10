# Data Documentation

## Source and generation

All data are generated locally by `generate_data.py` using NumPy's fixed random seed. This is a synthetic, reproducible case-study dataset created for this capstone; it is not downloaded from PesaPap, a bank, a mobile-money operator, or any external organisation.

Run from the repository root:

```bash
python generate_data.py
```

The script creates:
- `data/raw/users.csv` — 5,000 records
- `data/raw/transactions.csv` — 20,000 records
- `data/raw/experiment.csv` — 5,000 records

The files are regenerated deterministically using the same seed. No external data licence applies; the generator and project code are provided for educational use. Access date: 10 December 2026 (project generation date).

## Data dictionary

### users
| Field | Description |
|---|---|
| user_id | Artificial unique customer key |
| signup_date | Date of account registration |
| county | Simulated Kenyan county |
| acquisition_channel | Simulated acquisition source |

### transactions
| Field | Description |
|---|---|
| txn_id | Artificial transaction key |
| user_id | Foreign key to users |
| txn_date | Simulated transaction date |
| product | Simulated transaction category |
| amount_kes | Transaction amount in Kenyan shillings |

### experiment
| Field | Description |
|---|---|
| user_id | Artificial user key |
| test_group | A = standard onboarding; B = simplified onboarding |
| converted | Binary conversion outcome (0/1) |

## Ethics and privacy statement

The data are entirely synthetic. They contain no names, telephone numbers, national identity numbers, account numbers, precise addresses, or real payment details. `user_id` and `txn_id` are randomly generated artificial identifiers and cannot identify a real person. No attempt is made to identify individuals. Outputs report aggregated groups and segments only. The project must not be represented as evidence about actual PesaPap customers.
