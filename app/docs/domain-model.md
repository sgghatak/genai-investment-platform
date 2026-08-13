# Domain Model

## Core Philosophy

The platform models the investment domain rather than the structure of the Google Sheet.

Google Sheets are treated as one possible data source.

---

## PortfolioSource

Represents where investment data originates.

Examples

- Google Sheet
- CSV
- Broker API

Relationship

PortfolioSource (1) → (N) Investment

---

## Investment

Represents a financial instrument.

Examples

- DSP Global Innovation Overseas Equity FoF
- PGIM India Emerging Markets FoF

Attributes

- AMFI Code
- Scheme Name
- Sheet Name
- Asset Type
- Currency

Relationship

Investment (1) → (N) Transaction

Investment metadata changes infrequently.

---

## Transaction

The `transactions` table stores immutable financial events associated with an investment.

### Columns

| Column             | Type                     | Nullable | Description                       |
| ------------------ | ------------------------ | -------: | --------------------------------- |
| `id`               | UUID                     |       No | Primary key                       |
| `investment_id`    | UUID                     |       No | Investment owning the transaction |
| `transaction_date` | DATE                     |       No | Date of the financial event       |
| `transaction_type` | ENUM                     |       No | Purchase, redemption, or dividend |
| `amount`           | NUMERIC(18,2)            |       No | Transaction amount                |
| `units`            | NUMERIC(18,6)            |      Yes | Units involved in the transaction |
| `price`            | NUMERIC(18,6)            |      Yes | Price/NAV per unit                |
| `created_at`       | TIMESTAMP WITH TIME ZONE |       No | Record creation time              |
| `updated_at`       | TIMESTAMP WITH TIME ZONE |       No | Record update time                |

### Relationships

```text
PortfolioSource (1)
        │
        ▼
Investment (N)
        │
        ▼
Transaction (N)
```

A Transaction belongs to exactly one Investment.

### Constraints

* `investment_id` references `investments.id`.
* Deleting an Investment cascades to its Transactions.
* `amount` is required.
* `units` and `price` may be NULL for transaction types that do not require them.
* Financial values use PostgreSQL `NUMERIC` rather than floating-point types.

### Transaction Types

Version 1:

* `PURCHASE`
* `REDEMPTION`
* `DIVIDEND`

Additional transaction types should only be added when required by actual data.

### Derived Values

The following are not stored in `transactions`:

* Current holdings
* Market value
* Profit/Loss
* Return
* Portfolio allocation
* XIRR

These are calculated from transactions and market data.


Transactions are the source of truth.

---

## Analytics

Everything else is derived.

Examples

- Holdings
- Portfolio Summary
- Returns
- Allocation
- XIRR