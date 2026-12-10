# Executive Summary — PesaPap Growth, Engagement and Retention Analytics

## Big idea
PesaPap should manage growth using acquisition quality, customer engagement and retention together—not registrations alone. This is a synthetic Kenya-focused mobile-money case study.

## Key findings
- The largest transaction-value acquisition channel in this simulation is **Social Media**, contributing **KES 2,893,781**.
- The highest-value transaction product is **<bound method Series.prod of product         P2P Transfer
transactions            6638
value_kes         3826746.49
avg_ticket            576.49
Name: 0, dtype: object>**, contributing **KES 3,826,746**.
- The dataset contains **5,000** registered synthetic users and **4,895** transacting users (97.9%).
- Group A conversion is **10.5%** and Group B conversion is **13.2%**; the absolute difference is **2.7%** and chi-square p-value is **0.0040**.
- RFM segmentation and monthly cohort retention are available in the EDA notebook and generated charts.

## Recommendations
1. Evaluate acquisition channels on downstream transaction engagement and value, not registrations alone.
2. Use cohort retention to identify early lifecycle drop-off and test targeted onboarding education.
3. Prioritise re-engagement for low-recency customers; protect and learn from high-frequency, high-value segments.
4. If the simulated onboarding difference is significant, treat it as a reason to run a properly powered real-world test—not as proof of expected commercial uplift.
5. Monitor active transacting users, transaction frequency, transaction value, average ticket and retention as a balanced scorecard.

## Impact
The workflow provides a repeatable framework for Growth, Product and Customer Experience teams to assess acquisition quality and identify retention opportunities. Commercial impact must be validated using governed real data.

## Limitations
All records are synthetic and generated from assumptions. Findings do not describe actual PesaPap customers or transactions. Synthetic test outcomes do not establish causal effects in a real product. No individual-level decisions should be made from this dataset.
