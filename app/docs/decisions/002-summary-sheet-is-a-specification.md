# ADR 002

## Title

Google Summary Sheet is a specification.

## Status

Accepted

## Decision

The Summary worksheet is never imported.

The importer reads only investment metadata and transaction rows.

The Summary worksheet is used as an integration test.

## Consequences

Advantages

- Avoids duplicated data.
- Verifies analytics.
- Ensures importer correctness.