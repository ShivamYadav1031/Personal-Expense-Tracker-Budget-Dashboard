"""Small automated smoke test of cleaning logic with deliberately messy records."""
from pathlib import Path
import tempfile
import pandas as pd
from expense_cleaning import clean_file

rows = [
    ["X1", "2025-01-01", "Coffee shop", "", "Expense", 100, ""],
    ["X2", "2025-12-31", "Refund returned purchase", "", "Refund", 25, "X1"],
    ["X3", "not-a-date", "Unknown transaction", "Uncategorized", "Expense", 10, ""],
    ["X4", "2025-02-10", "Test", "", "Expense", -1, ""],
    ["X1", "2025-03-10", "Duplicate ID", "", "Expense", 5, ""],
]
cols = ["Transaction_ID", "Transaction_Date", "Description", "Category", "Transaction_Type", "Amount", "Refund_Reference"]
with tempfile.TemporaryDirectory() as tmp:
    source = Path(tmp) / "test.csv"
    pd.DataFrame(rows, columns=cols).to_csv(source, index=False)
    clean_file(str(source))
    valid = pd.read_csv(Path(tmp) / "cleaned_expenses.csv")
    flagged = pd.read_csv(Path(tmp) / "data_quality_issues.csv")
    assert len(valid) == 2, f"Expected 2 valid records, found {len(valid)}"
    assert len(flagged) == 3, f"Expected 3 flagged records, found {len(flagged)}"
    assert "Refund" in valid.Transaction_Type.values, "Refund entry was not retained"
    assert valid.loc[valid.Transaction_ID == "X1", "Transaction_Date"].iloc[0] == "2025-01-01", "Start boundary date failed"
    assert "Invalid date" in flagged.Data_Quality_Status.values, "Invalid date not flagged"
    assert "Non-positive amount" in flagged.Data_Quality_Status.values, "Negative amount not flagged"
    assert "Duplicate ID" in flagged.Data_Quality_Status.values, "Duplicate not flagged"
print("PASS: refund, month-boundary dates, invalid date, negative amount and duplicate ID tested")
