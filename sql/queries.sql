-- PesaPap Growth, Engagement and Retention Analytics

-- 1. JOIN: monthly transaction value by acquisition channel.
SELECT u.acquisition_channel, strftime('%Y-%m', t.txn_date) AS txn_month,
       COUNT(*) AS transaction_count,
       ROUND(SUM(t.amount_kes), 2) AS transaction_value_kes
FROM transactions t
JOIN users u ON t.user_id = u.user_id
GROUP BY u.acquisition_channel, txn_month
ORDER BY txn_month, transaction_value_kes DESC;

-- 2. GROUP BY + HAVING: counties with at least 300 transactions.
SELECT u.county, COUNT(t.txn_id) AS transaction_count,
       ROUND(SUM(t.amount_kes), 2) AS value_kes
FROM users u JOIN transactions t ON u.user_id = t.user_id
GROUP BY u.county
HAVING COUNT(t.txn_id) >= 300
ORDER BY value_kes DESC;

-- 3. Window function: rank acquisition channels by transaction value.
WITH channel_value AS (
  SELECT u.acquisition_channel, SUM(t.amount_kes) AS value_kes
  FROM users u JOIN transactions t ON u.user_id = t.user_id
  GROUP BY u.acquisition_channel
)
SELECT acquisition_channel, ROUND(value_kes, 2) AS value_kes,
       RANK() OVER (ORDER BY value_kes DESC) AS value_rank
FROM channel_value;

-- 4. Monthly active transacting users.
SELECT strftime('%Y-%m', txn_date) AS txn_month,
       COUNT(DISTINCT user_id) AS active_users,
       COUNT(*) AS transactions
FROM transactions
GROUP BY txn_month ORDER BY txn_month;

-- 5. Product performance.
SELECT product, COUNT(*) AS transactions,
       ROUND(AVG(amount_kes), 2) AS average_ticket_kes,
       ROUND(SUM(amount_kes), 2) AS total_value_kes
FROM transactions
GROUP BY product
ORDER BY total_value_kes DESC;

-- 6. Cohort signup counts by month.
SELECT strftime('%Y-%m', signup_date) AS signup_cohort,
       COUNT(*) AS acquired_users
FROM users
GROUP BY signup_cohort ORDER BY signup_cohort;
