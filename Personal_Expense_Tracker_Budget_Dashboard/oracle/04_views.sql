CREATE OR REPLACE VIEW v_monthly_category_spend AS
SELECT TRUNC(t.transaction_date,'MM') month_start,
       c.category_name,
       SUM(CASE WHEN t.transaction_type='Expense' THEN t.amount
                WHEN t.transaction_type='Refund' THEN -t.amount ELSE 0 END) net_spend
FROM transactions t JOIN categories c ON c.category_id=t.category_id
WHERE t.transaction_type IN ('Expense','Refund')
GROUP BY TRUNC(t.transaction_date,'MM'), c.category_name;
