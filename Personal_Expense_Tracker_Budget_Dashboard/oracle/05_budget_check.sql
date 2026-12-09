-- PL/SQL budget check: net spending (Expense less Refund) for month/category
CREATE OR REPLACE PROCEDURE check_budget(
  p_month IN DATE,
  p_category_id IN NUMBER
) AS
  v_budget NUMBER := 0;
  v_net_spend NUMBER := 0;
BEGIN
  SELECT budget_amount INTO v_budget
  FROM budgets
  WHERE TRUNC(budget_month,'MM')=TRUNC(p_month,'MM')
    AND category_id=p_category_id;

  SELECT NVL(SUM(CASE WHEN transaction_type='Expense' THEN amount
                      WHEN transaction_type='Refund' THEN -amount ELSE 0 END),0)
  INTO v_net_spend
  FROM transactions
  WHERE category_id=p_category_id
    AND transaction_type IN ('Expense','Refund')
    AND transaction_date >= TRUNC(p_month,'MM')
    AND transaction_date < ADD_MONTHS(TRUNC(p_month,'MM'),1);

  IF v_net_spend > v_budget THEN
    DBMS_OUTPUT.PUT_LINE('BUDGET BREACH: Net spending '||v_net_spend||
                         ' exceeds budget '||v_budget);
  ELSE
    DBMS_OUTPUT.PUT_LINE('WITHIN BUDGET: Net spending '||v_net_spend||
                         ' / budget '||v_budget);
  END IF;
EXCEPTION
  WHEN NO_DATA_FOUND THEN
    DBMS_OUTPUT.PUT_LINE('No budget found for this month/category.');
END;
/
-- Example: EXEC check_budget(DATE '2025-01-01', 1);
