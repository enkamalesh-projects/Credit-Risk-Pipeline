# Data Dictionary

## Customers

| Column | Type | Description |
|---|---|---|
| `customer_id` | Integer | Unique customer identifier |
| `date_of_birth` | Date | Customer date of birth |
| `location` | String | Customer location |
| `annual_income` | Numeric | Annual customer income |
| `open_date` | Date | Customer relationship opening date |

## Accounts

| Column | Type | Description |
|---|---|---|
| `account_id` | Integer | Unique account identifier |
| `customer_id` | Integer | Customer owning the account |
| `account_type` | String | Account type |
| `balance` | Numeric | Current account balance |
| `credit_limit` | Numeric | Account credit limit |
| `opened_date` | Date | Account opening date |
| `status` | String | Account status |

## Transactions

| Column | Type | Description |
|---|---|---|
| `transaction_id` | Integer | Unique transaction identifier |
| `account_id` | Integer | Account associated with transaction |
| `transaction_date` | Date | Transaction date |
| `amount` | Numeric | Transaction amount |
| `transaction_type` | String | Transaction type |
| `merchant` | String | Merchant or transaction channel |
| `status` | String | Transaction status |

## Defaults

| Column | Type | Description |
|---|---|---|
| `account_id` | Integer | Account associated with default |
| `default_date` | Date | Default date |
| `default_amount` | Numeric | Amount associated with default |
| `recovery_amount` | Numeric | Amount recovered |

## Gold Features

The Gold layer contains customer-level risk features including:

- `transaction_count`
- `active_transaction_days`
- `total_transaction_amount`
- `average_transaction_amount`
- `failed_transaction_count`
- `failed_transaction_rate`
- `default_count`
- `total_default_amount`
- `total_recovery_amount`
- `credit_utilization`