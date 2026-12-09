# Data Quality & Test Plan
| Test | Expected result |
|---|---|
| Unknown merchant/category | Category becomes Uncategorized and is reported |
| Refund | Separate transaction type; deducted from net expense |
| 31 Jan / 1 Feb | Date filters place each record in correct month |
| Duplicate transaction ID | Later duplicate flagged |
| Missing amount | Row flagged |
| Invalid date | Row flagged |
| Non-positive amount | Row flagged |
| Budget below spending | PL/SQL reports breach |
| Budget equals spending | Not breach (strict greater-than rule) |
| Monthly totals | Reconcile to cleaned source after defined transformations |

## Reconciliation
Compare monthly sums by transaction type across cleaned CSV, Oracle SQL aggregates and Power BI. Document differences and root cause. Amounts are in INR.
