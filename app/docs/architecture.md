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