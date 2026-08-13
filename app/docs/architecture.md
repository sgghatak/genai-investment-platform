# Architecture

## Goal

Build a personal investment platform that uses AI to analyze investment data.

The spreadsheet is an interface. The database is the system of record.

The platform is designed around immutable financial transactions.

AI is a consumer of the platform—not the platform itself.

---

## High-Level Architecture

External Sources
        │
        ▼
PortfolioSource
        │
        ▼
Investment
        │
        ▼
Transaction
        │
        ▼
Analytics
        │
        ▼
AI / RAG

## Guiding Principles

The database is the system of record.

Google Sheets are an import source and user interface, not the data model.

The application stores immutable financial transactions.

Portfolio summaries, holdings, and analytics are derived from those transactions.

## Repository Layer

Repositories provide database access for domain entities.

Repositories should remain thin and focused on persistence concerns.

### Transaction Repository

Transactions represent financial history and are treated as immutable records.

The TransactionRepository therefore supports:

- Create a transaction
- Fetch a transaction by ID
- List transactions for an investment

The repository does not expose update or delete operations.

Business calculations and financial analytics do not belong in repositories.
They are handled by the service and analytics layers.