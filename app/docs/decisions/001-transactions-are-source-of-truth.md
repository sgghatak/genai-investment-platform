# ADR 001

## Title

Transactions are the source of truth.

## Status

Accepted

## Decision

The system stores immutable financial transactions.

Holdings, summaries, and analytics are derived from transactions.

## Consequences

Advantages

- No duplicated data.
- Easier validation.
- Better auditability.
- Matches financial systems.

Disadvantages

- Requires calculations for summaries.