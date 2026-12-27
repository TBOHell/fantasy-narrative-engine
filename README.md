# Fantasy Narrative Engine

Research and design repository for an independent, procedural-first fantasy world composer. The existing historical civilization generator is optional, not a prerequisite.

**Status:** Phase 38 SQL foundation and procedural composition design. The SQLite schema and original candidate catalog are loadable; structural tests pass. The production composer, semantic validator, pattern interpreter and sampler are not yet implemented. SQL-backed graph persistence is approved; SQLite is the initial runnable candidate (see [ADR 001](design/decisions/ADR-001-embedded-SQL-storage.md)). Earlier simulation prototypes are historical research artifacts, not the new engine.

## Current engineering checkpoint

| File | Purpose |
|---|---|
| [Phase 38 architecture](design/Phase_38_SQL_and_Procedural_Architecture.md) | Current physical design, procedural contracts, authority, limitations, build order |
| [SQL schema](schema/001_initial.sql) | Fresh database schema, graph roles, scoped records, immutable revisions and views |
| [Starter catalog seed](schema/002_starter_catalog.sql) | Load 19 types, 15 predicates, 13 original patterns and one device into a sealed release |
| [Catalog JSON](catalog/starter_catalog.json) | Original machine-readable candidate contracts; not yet executable generation rules |
| [Seed builder](catalog/build_seed.py) | Reproduce the catalog JSON and SQL seed |
| [Query examples](schema/query_examples.sql) | Pinned graph queries and separated assertions/claims |
| [Storage tests](tests/test_schema.py) | Standard-library structural and contract tests |

Run tests from the repository root:

```sh
python -m unittest discover -s tests -v
```

Phase 38 is a continuation of the [Phase 36 research master](research/Holistic_Fantasy_Worldbuilding_Master_Research_Phase_36.md), [technical design v0.2](design/Fantasy_Narrative_Engine_Technical_Design_v0.2.md) and ADR 001. Historical files are preserved unchanged. The new schema targets fresh world databases only: **never apply it to the historical knowledge graph.**

The research import is organized under `research/`, `design/`, `reviews/`, `archive/`, and `experiments/`. See [the import manifest](IMPORT_MANIFEST.md) for verification of all 41 distinct original source artifacts, including the original SQLite knowledge graph and both causal laboratory result CSVs. New Phase 38 engineering files are not historical import artifacts.
