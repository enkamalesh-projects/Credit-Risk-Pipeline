from pathlib import Path
import random
from datetime import datetime, timedelta

import pandas as pd


# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

SEED = 42

NUM_CUSTOMERS = 1000
NUM_ACCOUNTS = 1500
NUM_TRANSACTIONS = 10000
NUM_DEFAULTS = 30

START_DATE = datetime(2022, 1, 1)
TRANSACTION_START = datetime(2025, 1, 1)
TRANSACTION_END = datetime(2025, 12, 31)

OUTPUT_DIR = Path(__file__).resolve().parents[2] / "data" / "generated"


# ---------------------------------------------------------
# Reference values
# ---------------------------------------------------------

LOCATIONS = [
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Hyderabad",
    "Chennai",
    "Pune",
    "Kolkata",
    "Ahmedabad",
]

ACCOUNT_TYPES = [
    "SAVINGS",
    "CURRENT",
    "CREDIT",
]

ACCOUNT_STATUSES = [
    "ACTIVE",
    "CLOSED",
]

TRANSACTION_TYPES = [
    "PAYMENT",
    "TRANSFER",
    "WITHDRAWAL",
    "PURCHASE",
]

MERCHANTS = [
    "Amazon",
    "Flipkart",
    "Walmart",
    "ATM",
    "Uber",
    "Swiggy",
    "Myntra",
    "Utility",
]

TRANSACTION_STATUSES = [
    "SUCCESS",
    "FAILED",
]


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

def random_date(start_date, end_date):
    """Return a random datetime between two dates."""
    delta = end_date - start_date
    random_seconds = random.randint(0, int(delta.total_seconds()))
    return start_date + timedelta(seconds=random_seconds)


# ---------------------------------------------------------
# Customers
# ---------------------------------------------------------

def generate_customers():
    customers = []

    for customer_id in range(1, NUM_CUSTOMERS + 1):
        date_of_birth = random_date(
            datetime(1965, 1, 1),
            datetime(2000, 12, 31),
        )

        open_date = random_date(
            datetime(2022, 1, 1),
            datetime(2022, 12, 31),
        )

        annual_income = random.randint(
            300_000,
            3_000_000,
        )

        customers.append(
            {
                "customer_id": customer_id,
                "date_of_birth": date_of_birth,
                "location": random.choice(LOCATIONS),
                "annual_income": annual_income,
                "open_date": open_date.date(),
            }
        )

    return pd.DataFrame(customers)


# ---------------------------------------------------------
# Accounts
# ---------------------------------------------------------

def generate_accounts(customers):
    accounts = []

    customer_ids = customers["customer_id"].tolist()

    for account_id in range(100001, 100001 + NUM_ACCOUNTS):

        customer_id = random.choice(customer_ids)

        account_type = random.choice(ACCOUNT_TYPES)

        balance = round(
            random.uniform(1_000, 500_000),
            2,
        )

        credit_limit = round(
            random.uniform(50_000, 1_000_000),
            2,
        )

        opened_date = random_date(
            datetime(2022, 1, 1),
            datetime(2024, 12, 31),
        )

        status = random.choices(
            ACCOUNT_STATUSES,
            weights=[95, 5],
            k=1,
        )[0]

        accounts.append(
            {
                "account_id": account_id,
                "customer_id": customer_id,
                "account_type": account_type,
                "balance": balance,
                "credit_limit": credit_limit,
                "opened_date": opened_date.date(),
                "status": status,
            }
        )

    return pd.DataFrame(accounts)


# ---------------------------------------------------------
# Transactions
# ---------------------------------------------------------

def generate_transactions(accounts):
    transactions = []

    account_ids = accounts["account_id"].tolist()

    for transaction_id in range(1, NUM_TRANSACTIONS + 1):

        transaction_date = random_date(
            TRANSACTION_START,
            TRANSACTION_END,
        )

        transactions.append(
            {
                "transaction_id": transaction_id,
                "account_id": random.choice(account_ids),
                "transaction_date": transaction_date.date(),
                "amount": round(
                    random.uniform(100, 100_000),
                    2,
                ),
                "transaction_type": random.choice(
                    TRANSACTION_TYPES
                ),
                "merchant": random.choice(MERCHANTS),
                "status": random.choices(
                    TRANSACTION_STATUSES,
                    weights=[95, 5],
                    k=1,
                )[0],
            }
        )

    return pd.DataFrame(transactions)


# ---------------------------------------------------------
# Defaults
# ---------------------------------------------------------

def generate_defaults(accounts):
    defaults = []

    # Prefer active accounts for default events.
    eligible_accounts = accounts[
        accounts["status"] == "ACTIVE"
    ]["account_id"].tolist()

    default_accounts = random.sample(
        eligible_accounts,
        NUM_DEFAULTS,
    )

    for account_id in default_accounts:

        default_amount = round(
            random.uniform(10_000, 500_000),
            2,
        )

        recovery_amount = round(
            default_amount * random.uniform(0, 0.8),
            2,
        )

        defaults.append(
            {
                "account_id": account_id,
                "default_date": random_date(
                    datetime(2025, 1, 1),
                    datetime(2025, 12, 31),
                ).date(),
                "default_amount": default_amount,
                "recovery_amount": recovery_amount,
            }
        )

    return pd.DataFrame(defaults)


# ---------------------------------------------------------
# Main
# ---------------------------------------------------------

def main():
    random.seed(SEED)

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    print("Generating customers...")
    customers = generate_customers()

    print("Generating accounts...")
    accounts = generate_accounts(customers)

    print("Generating transactions...")
    transactions = generate_transactions(accounts)

    print("Generating defaults...")
    defaults = generate_defaults(accounts)

    customers.to_csv(
        OUTPUT_DIR / "customers.csv",
        index=False,
    )

    accounts.to_csv(
        OUTPUT_DIR / "accounts.csv",
        index=False,
    )

    transactions.to_csv(
        OUTPUT_DIR / "transactions.csv",
        index=False,
    )

    defaults.to_csv(
        OUTPUT_DIR / "defaults.csv",
        index=False,
    )

    print()
    print("Data generation complete.")
    print(f"Output directory: {OUTPUT_DIR}")
    print(f"Customers: {len(customers)}")
    print(f"Accounts: {len(accounts)}")
    print(f"Transactions: {len(transactions)}")
    print(f"Defaults: {len(defaults)}")


if __name__ == "__main__":
    main()