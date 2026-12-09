# Power BI dashboard
## Data
Import `cleaned_expenses.csv` and a budget CSV/table into Power BI. For a more normalized model, create a Date dimension and Category dimension.

## Suggested visuals
- Card: Total Income, Gross Expenses, Total Refunds, Net Expenses, Net Savings, Budget Remaining
- Pie/donut: Net spending by category
- Line chart: Net expenses by month
- Clustered column: Budget vs Net Expenses by category
- Matrix: Category, budget, net expense, remaining budget, breach flag
- Table: transactions, date, description, category, transaction type, amount

## Slicers
Date/year/month, category, transaction type. Enable drill-down from year to month and category.

## Model
Date and Category dimensions should filter the transactions fact and budget fact. Keep budget grain at month-category. Create a month key (YYYYMM) in both fact tables and relate to a Month dimension if using monthly budget grain. Avoid direct many-to-many relationships where possible.

## PBIX
The `.pbix` file must be saved from Power BI Desktop after building visuals. This package includes the data, measures and layout guide, but cannot produce a genuine PBIX binary without Power BI Desktop.
