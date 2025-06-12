# Power BI

Power BI is the reporting and visualization layer of the Credit Risk Pipeline.

## Data Source

Power BI consumes the Databricks Gold layer rather than accessing Bronze or Silver data directly.

Primary analytical dataset:

```text
credit_risk.gold.customer_risk_features
```

## Dashboard

The planned dashboard provides three main views.

### Portfolio Overview

Key metrics:

- Total customers
- Total accounts
- Total transaction amount
- Total defaults
- Total default amount
- Average credit utilization
- Failed transaction rate

### Risk Analysis

Planned visualisations include:

- Risk-score distribution
- Customer risk categories
- Credit utilization
- Default activity
- Failed transaction rate
- Transaction behaviour

### Customer Analysis

Risk can be analysed by:

- Location
- Annual income
- Account type
- Account status
- Risk category

## Data Flow

```text
Databricks Gold
      │
      ▼
   Power BI
      │
      ▼
Risk Dashboard
```

## Deployment

The Power BI report will be created after the Databricks Gold layer is available.

The risk score in this project is synthetic and intended for data engineering and analytics demonstration.