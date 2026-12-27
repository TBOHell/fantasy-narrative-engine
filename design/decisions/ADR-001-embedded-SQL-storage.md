# ADR 001 — Embedded SQL graph storage

**Status:** Approved by the user, 2026-12-27.

Use an embedded SQL database (SQLite as the initial candidate) for the procedural-first narrative engine's persistent graph model. A dedicated graph database is not required. Preserve typed entities, relationships, stable identities, scoped laws, canon and revision semantics. The storage choice does not alter the approved independent composer direction or make the existing civilization generator mandatory.

Schema, migrations, traversal implementation and performance acceptance remain to be specified. This is a decision record, not a claim of implementation or testing.
