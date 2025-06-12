# Data Quality

Data quality checks protect the Silver and Gold layers from invalid or inconsistent source data.

## Checks

### Completeness

Required identifiers must not be null:

```text
customer_id
account_id
transaction_id
```

### Uniqueness

Primary identifiers must be unique:

```text
customer_id
account_id
transaction_id
```

### Validity

Financial values must satisfy basic business rules:

```text
annual_income > 0
balance >= 0
credit_limit > 0
transaction amount > 0
default amount > 0
recovery amount >= 0
```

### Referential Integrity

Relationships must remain valid:

```text
customers
    │
    ▼
accounts
    │
    ▼
transactions

accounts
    │
    ▼
defaults
```

For example, every `account_id` in transactions must exist in accounts.

## Pipeline Behaviour

```text
Bronze
  │
  ▼
Quality Checks
  │
  ├── PASS ──► Silver ──► Gold
  │
  └── FAIL ──► Pipeline Failure
```

Critical quality failures should stop downstream processing rather than produce an unreliable Gold dataset.

## Implementation

Reusable validation logic is maintained under:

```text
src/quality/data_quality.py
```

Databricks applies the relevant checks during the transformation process.