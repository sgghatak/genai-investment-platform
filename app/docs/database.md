# Database Design

## Overview

The database is designed around the investment domain rather than any specific data source.

External systems (Google Sheets, CSV files, broker APIs) import immutable financial transactions into the database.

Derived values such as holdings, portfolio summaries, gains/losses, and returns are calculated from transactions.

---

## Design Principles

- Store immutable facts.
- Compute derived values.
- Keep market data separate from investment metadata.
- Use UUID primary keys.
- Prefer explicit relationships and constraints.
- Keep the schema normalized.

---

## Entity Relationship Diagram

PortfolioSource (1)
        │
        ▼
Investment (N)
        │
        ▼
Transaction (N)

---

## Entities

### PortfolioSource

Represents an external source of investment data.

Examples

- Google Sheets
- CSV
- Broker API

---

### Investment

Represents a financial instrument.

Examples

- Mutual Fund
- ETF
- Stock

Investment stores metadata only.

---

### Transaction

Represents immutable financial events.

Examples

- Purchase
- Redemption
- Dividend

Transactions are the source of truth.

---

## Derived Data

The following are never stored directly.

- Holdings
- Portfolio Summary
- Cost Basis
- Market Value
- Gain/Loss
- Returns
- Asset Allocation

These values are computed from transactions and market data.