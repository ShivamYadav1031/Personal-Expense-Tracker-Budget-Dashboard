# Oracle data loading
1. Run `01_create_tables.sql` in Oracle SQL Developer.
2. Import `data/cleaned_expenses.csv` using SQL Developer's table import wizard into a staging table (create a staging table matching the CSV columns first).
3. Map `Category` text to `categories.category_id` and load into `transactions`. Use the provided mapping notes and SQL scripts.
4. Populate `budgets` with monthly category limits.
5. Run queries and PL/SQL procedure after loading.

For a simple CSV import, create a staging table first with `transaction_id`, `transaction_date` (date text), `description`, `category_name`, `transaction_type`, `amount`, `refund_reference`, `data_quality_status`, `month_key`; then transform to normalized tables.
