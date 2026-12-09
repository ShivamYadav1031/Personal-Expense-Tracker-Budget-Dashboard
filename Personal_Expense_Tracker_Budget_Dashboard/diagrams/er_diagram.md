# Entity relationship / star schema diagram

```mermaid
erDiagram
    DIM_CATEGORY ||--o{ FACT_TRANSACTION : categorizes
    DIM_DATE ||--o{ FACT_TRANSACTION : dates
    DIM_CATEGORY ||--o{ FACT_BUDGET : budgets
    DIM_DATE ||--o{ FACT_BUDGET : month
    FACT_TRANSACTION {
      string Transaction_ID PK
      date Transaction_Date FK
      string Category FK
      string Transaction_Type
      decimal Amount
      string Refund_Reference
    }
    DIM_CATEGORY {
      int Category_ID PK
      string Category_Name
    }
    DIM_DATE {
      date Date_Key PK
      int Year
      int Month
      string Month_Name
    }
    FACT_BUDGET {
      int Budget_ID PK
      int Category_ID FK
      int Year FK
      int Month FK
      decimal Budget_Amount
    }
```

The transaction CSV is the source fact. Oracle load steps explain how to map category names to category IDs in the normalized schema.
