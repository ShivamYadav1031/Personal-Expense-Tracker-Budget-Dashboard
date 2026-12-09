-- Monthly gross expenses, income and refunds
SELECT TO_CHAR(transaction_date,'YYYY-MM') month_key,
       transaction_type, SUM(amount) total_amount
FROM transactions
GROUP BY TO_CHAR(transaction_date,'YYYY-MM'), transaction_type
ORDER BY month_key, transaction_type;

-- Category expense totals (gross expenses)
SELECT c.category_name, SUM(t.amount) gross_expense
FROM transactions t JOIN categories c ON c.category_id=t.category_id
WHERE t.transaction_type='Expense'
GROUP BY c.category_name ORDER BY gross_expense DESC;

-- Net category spending = Expense minus Refund
SELECT c.category_name,
       SUM(CASE WHEN t.transaction_type='Expense' THEN t.amount
                WHEN t.transaction_type='Refund' THEN -t.amount ELSE 0 END) net_spend
FROM transactions t JOIN categories c ON c.category_id=t.category_id
GROUP BY c.category_name ORDER BY net_spend DESC;

-- Month-end boundary-safe filter: use half-open date range
SELECT * FROM transactions
WHERE transaction_date >= DATE '2025-01-01'
  AND transaction_date <  DATE '2025-02-01';
