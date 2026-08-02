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

Represents immutable investment activity.

Examples

- Purchase
- Redemption
- Dividend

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