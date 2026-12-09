"""
Clean and categorize expense CSV data.
Usage: python python/expense_cleaning.py data/sample_expenses.csv
"""
import sys
from pathlib import Path
import pandas as pd

CATEGORY_RULES = {
    "food": ["swiggy", "restaurant", "cafe", "food delivery"],
    "transport": ["uber", "metro", "auto", "fuel"],
    "shopping": ["amazon", "clothing", "online shopping", "returned purchase"],
    "utilities": ["electricity", "mobile recharge", "internet"],
    "education": ["college fee", "books", "course"],
    "entertainment": ["movie", "gaming", "streaming"],
    "health": ["pharmacy", "clinic", "medical"],
    "groceries": ["grocery", "supermarket", "vegetables"],
}

def categorize(description, existing):
    if existing and str(existing).strip().lower() not in ("", "nan", "uncategorized"):
        return str(existing).strip().title()
    text = str(description).lower()
    for category, keywords in CATEGORY_RULES.items():
        if any(word in text for word in keywords):
            return category.title()
    return "Uncategorized"

def clean_file(input_file):
    df = pd.read_csv(input_file)
    required = ["Transaction_ID","Transaction_Date","Description","Category","Transaction_Type","Amount","Refund_Reference"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"], errors="coerce")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df["Category"] = df.apply(lambda r: categorize(r["Description"], r["Category"]), axis=1)
    df["Transaction_Type"] = df["Transaction_Type"].astype(str).str.strip().str.title()
    df["Description"] = df["Description"].fillna("No description")
    df["Refund_Reference"] = df["Refund_Reference"].fillna("")
    df["Data_Quality_Status"] = "Valid"
    df.loc[df["Transaction_Date"].isna(), "Data_Quality_Status"] = "Invalid date"
    df.loc[df["Amount"].isna(), "Data_Quality_Status"] = "Missing/invalid amount"
    df.loc[df["Amount"] <= 0, "Data_Quality_Status"] = "Non-positive amount"
    df.loc[~df["Transaction_Type"].isin(["Expense","Income","Refund"]), "Data_Quality_Status"] = "Invalid transaction type"
    duplicate = df.duplicated(subset=["Transaction_ID"], keep="first")
    df.loc[duplicate, "Data_Quality_Status"] = "Duplicate ID"
    valid = df[df["Data_Quality_Status"] == "Valid"].copy()
    valid["Month_Key"] = valid["Transaction_Date"].dt.strftime("%Y%m")
    valid["Transaction_Date"] = valid["Transaction_Date"].dt.strftime("%Y-%m-%d")
    invalid = df[df["Data_Quality_Status"] != "Valid"].copy()
    invalid["Transaction_Date"] = invalid["Transaction_Date"].dt.strftime("%Y-%m-%d")
    out = Path(input_file).parent
    valid.to_csv(out / "cleaned_expenses.csv", index=False)
    invalid.to_csv(out / "data_quality_issues.csv", index=False)
    print(f"Valid rows: {len(valid)} | flagged rows: {len(invalid)}")
    print(f"Saved: {out/'cleaned_expenses.csv'} and {out/'data_quality_issues.csv'}")
if __name__ == "__main__":
    clean_file(sys.argv[1] if len(sys.argv)>1 else "data/sample_expenses.csv")
