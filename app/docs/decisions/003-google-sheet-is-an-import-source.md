# ADR 003

## Title

Google Sheets are an import source, not the system of record.

## Status

Accepted

## Context

The initial implementation uses Google Sheets to maintain investment data.

Although the spreadsheet contains summaries and calculated values, only immutable investment metadata and transaction data are imported.

## Decision

Google Sheets are treated as an external import source.

The PostgreSQL database becomes the authoritative system of record.

Portfolio summaries, holdings, and analytics are computed from imported transactions.

## Consequences

Advantages

- Provider independent
- Supports multiple import sources
- Eliminates duplicated derived data
- Easier validation and testing

Disadvantages

- Requires analytics layer to reproduce summary values