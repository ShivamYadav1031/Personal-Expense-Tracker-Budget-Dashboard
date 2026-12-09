"""Generate reproducible charts and summary statistics from cleaned transactions."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "cleaned_expenses.csv"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)
df = pd.read_csv(DATA)
df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"], errors="coerce")
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
df["Month"] = df["Transaction_Date"].dt.to_period("M").astype(str)
expense = df[df.Transaction_Type == "Expense"].groupby("Month").Amount.sum()
refund = df[df.Transaction_Type == "Refund"].groupby("Month").Amount.sum()
income = df[df.Transaction_Type == "Income"].groupby("Month").Amount.sum()
net = expense.subtract(refund, fill_value=0).sort_index()
cat = df[df.Transaction_Type.isin(["Expense", "Refund"])].pivot_table(index="Category", columns="Transaction_Type", values="Amount", aggfunc="sum", fill_value=0)
cat["Net"] = cat.get("Expense", 0) - cat.get("Refund", 0)
cat["Net"].sort_values(ascending=False).to_csv(REPORTS / "category_summary.csv", header=["Net_Expense_INR"])
net.to_csv(REPORTS / "monthly_summary.csv", header=["Net_Expense_INR"])

fig, ax = plt.subplots(figsize=(10, 5)); cat["Net"].sort_values(ascending=False).plot(kind="bar", ax=ax); ax.set_title("Net expense by category"); ax.set_ylabel("INR"); fig.tight_layout(); fig.savefig(REPORTS / "category_expenses.png", dpi=150); plt.close(fig)
fig, ax = plt.subplots(figsize=(10, 5)); net.plot(kind="line", marker="o", ax=ax); ax.set_title("Monthly net expense trend"); ax.set_ylabel("INR"); ax.set_xlabel("Month"); fig.tight_layout(); fig.savefig(REPORTS / "monthly_trend.png", dpi=150); plt.close(fig)

summary = f'''# Sample-data analysis\n\n> These results are computed from the project's synthetic sample transactions and are not real bank data.\n\n- Valid transaction rows analyzed: **{len(df)}**\n- Gross expense total: **₹{expense.sum():,.2f}**\n- Refund total: **₹{refund.sum():,.2f}**\n- Net expense total (expenses less refunds): **₹{net.sum():,.2f}**\n- Income total: **₹{income.sum():,.2f}**\n- Highest net-spending month: **{net.idxmax()}** (₹{net.max():,.2f})\n- Largest net-spending category: **{cat['Net'].idxmax()}** (₹{cat['Net'].max():,.2f})\n\n## Monthly net spending\n\n{net.to_frame("Net expense (INR)").to_markdown()}\n\n## Category net spending\n\n{cat["Net"].sort_values(ascending=False).to_frame("Net expense (INR)").to_markdown()}\n'''
(REPORTS / "sample_data_insights.md").write_text(summary, encoding="utf-8")
print(summary)
