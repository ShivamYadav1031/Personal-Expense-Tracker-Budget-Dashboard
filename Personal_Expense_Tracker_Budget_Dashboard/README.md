# Personal Expense Tracker and Budget Dashboard

**Domain:** Banking & Finance | **Tools:** Python (Pandas), Oracle SQL/PLSQL, Power BI (DAX)

## Overview
This educational analytics project cleans and categorizes transaction data, summarizes monthly and category-wise spending, handles refunds, checks category budgets, and outlines a Power BI dashboard for monitoring spending.

## Repository contents
- `data/` – synthetic transaction and budget datasets, cleaned sample data and test cases
- `python/` – cleaning/categorization and analysis scripts
- `oracle/` – table DDL, load guidance, queries, views and PL/SQL budget-check routine
- `powerbi/` – DAX measures and dashboard creation guide
- `reports/` – generated charts, data-quality plan, KPIs, analysis results and test cases
- `diagrams/` – ER/star schema diagram in Mermaid
- `documentation/` – report draft and GitHub publishing guide

## Run locally
Python 3.10+ recommended. From the repository root:

```bash
python -m pip install -r requirements.txt
python python/expense_cleaning.py data/sample_expenses.csv
python python/analysis.py
```

Cleaning creates `data/cleaned_expenses.csv` and `data/data_quality_issues.csv`. Analysis generates chart PNGs, CSV summaries and `reports/sample_data_insights.md`.

## Accounting convention
Amounts are positive. Transaction type determines meaning: **Expense** increases spending, **Refund** reduces net spending, **Income** is separate. Net expense is expenses minus refunds. The sample uses synthetic transactions only.

## Oracle
Use `oracle/01_create_tables.sql`, then the CSV load instructions in `oracle/02_load_instructions.md`; run query, view and budget-check scripts. Oracle execution is not included as an automated step and requires an Oracle database.

## Power BI
Use the cleaned CSV and budget file as sources, import the DAX measures and follow `powerbi/dashboard_build_guide.md`. Save the dashboard as a `.pbix` from Power BI Desktop. **This repository package includes the instructions and DAX but not a compiled `.pbix` file.**

## Results from the sample data
See [`reports/sample_data_insights.md`](reports/sample_data_insights.md) and the generated chart images. Values describe synthetic sample transactions, not actual personal banking records.

## GitHub publishing
See [`documentation/github_upload_steps.md`](documentation/github_upload_steps.md).

## Run the edge-case smoke test

```bash
python python/self_test.py
```

It creates a temporary test dataset and checks refunds, year-boundary dates, invalid date values, negative amounts and duplicate transaction IDs without modifying the main dataset.
