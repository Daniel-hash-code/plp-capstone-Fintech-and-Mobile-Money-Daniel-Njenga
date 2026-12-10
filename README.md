# PesaPap Growth, Engagement and Retention Analytics

**Track:** B — Fintech and Mobile Money  
**Project type:** Synthetic-data capstone case study  
**Author:** Daniel Kinyanjui Njenga  
**GitHub:** https://github.com/Daniel-hash-code

## 1. Business problem

PesaPap is a fictional Kenya-focused mobile-money product. Its Growth, Product and Customer Experience teams need evidence on acquisition-channel performance, transaction engagement, customer retention, product usage and onboarding conversion. This project analyses a reproducible synthetic dataset to identify where the business should focus acquisition and retention efforts.

The central question is: **How can PesaPap improve acquisition, transaction engagement and customer retention through data-driven decisions?**

## 2. Key analytical questions

1. Which acquisition channels attract the most users and the most engaged customers?
2. Which counties and transaction products contribute most to activity and transaction value?
3. How does monthly cohort retention change over time?
4. Which RFM customer segments contribute most value and which need re-engagement?
5. Does simplified onboarding (Group B) improve conversion compared with the standard flow (Group A)?

## 3. Dataset

The project generates three related CSV tables:
- `users.csv`: 5,000 synthetic users, signup date, county and acquisition channel.
- `transactions.csv`: 20,000 synthetic transactions linked to users.
- `experiment.csv`: 5,000 synthetic A/B test assignments and conversion outcomes.

All identifiers are artificial. No real customer, phone, account or payment information is used. A small number of deliberately introduced quality issues support the data-cleaning demonstration. The cleaning pipeline documents and handles them.

## 4. Tools

Python, pandas, NumPy, Matplotlib, SciPy, SQLite, SQL, Jupyter Notebook and openpyxl.

## 5. Repository structure

```text
.
├── data/
│   └── README.md
├── src/
│   └── cleaning.py
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_eda.ipynb
│   └── 03_analysis.ipynb
├── sql/
│   └── queries.sql
├── reports/
│   └── executive_summary.md
├── generate_data.py
├── requirements.txt
└── README.md
```

Generated CSVs, SQLite databases, charts, Excel workbooks and PDF slides are created by running the notebooks and are excluded from Git where appropriate.

## 6. Setup and reproducibility

Use Python 3.10 or newer.

```bash
git clone https://github.com/Daniel-hash-code/plp-capstone-Fintech-and-Mobile-Money-Daniel-Njenga.git
cd plp-capstone-Fintech-and-Mobile-Money-Daniel-Njenga
python -m venv .venv
```

Windows PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
jupyter notebook
```

Run notebooks in this order:
1. `notebooks/01_cleaning.ipynb`
2. `notebooks/02_eda.ipynb`
3. `notebooks/03_analysis.ipynb`

Each notebook locates the repository root automatically. The first notebook runs `generate_data.py`, cleans the tables, writes `data/processed/*.csv`, and loads the clean tables into `data/pesapap.sqlite`.

## 7. Deliverables

The notebooks generate:
- `reports/dashboard.png`
- `reports/stakeholder_summary.xlsx`
- `reports/slides.pdf`
- charts in `reports/figures/`
- `reports/executive_summary.md`


## Interactive Dashboard

Explore the interactive PesaPap Growth, Engagement and Retention Dashboard:

[Open the PesaPap Dashboard](https://datastudio.google.com/reporting/92d78a8b-2e81-400b-9fa5-a9877085d7d1)

The dashboard presents executive KPIs, acquisition channel performance, product and county transaction value, monthly transaction activity, RFM customer segmentation, cohort retention and onboarding A/B experiment results.

**Data disclaimer:** This project uses synthetically generated data for educational and analytical purposes. It does not represent actual PesaPap customers or transactions.

## 8. Limitations

This is a simulated case study, not an analysis of actual PesaPap customers or transactions. Findings are conditional on the assumptions and distributions in the generator. Synthetic associations do not establish causality. The A/B test is simulated; real rollout decisions require a properly powered experiment, guardrail metrics, and monitoring.
