# Phase 38 manual storage prototype

This working subset includes the Phase 38 schema, catalog, design and tests.
Run `python3 -m unittest discover -s tests -v` from this directory.

Open a fresh world database with `Repository(path, approve)`. The trusted
host supplies a callback that receives canonical JSON for each new command.
It must check authority and return a nonempty audit reference or deny by
returning None. Keep it local and synchronous because it holds the write lock.
Call `close()` when finished.

* `create(project, label, operation)` returns an empty main revision ID.
* `load(project, branch="main")` returns a detached snapshot. For historical
  reads use `export(project, revision)`. Serialize with json.dumps.
* `fork(project, branch, revision)` starts a new branch at that revision.
* `edit(project, branch, operation, snapshot)` imports a full replacement
  and returns its revision ID. Omitted rows are deleted in the new revision.
  Use the original project, release, format and base revision. Each table
  contains row dictionaries with the exact fields in repository.FIELDS.
  JSON columns contain encoded strings. See tests/test_repository.py for
  an example with two scopes, a monument, a builder and an assertion.
* Retry create or edit with the same operation ID and payload to recover
  the receipt. Changed requests need a new operation ID. Reload and reconcile
  after a stale edit.

The envelope transfers one snapshot within its original project. It excludes
history, approvals, views and catalog definitions. The studio wraps it with
a trace. Pass only the snapshot to edit. A preview with no project has no
accepted base revision. The studio uses create_from_preview on first save.

The repository checks relational structure and calls semantics.validate
inside the write transaction. See README.md for supported semantic rules.
The host callback is trusted and the studio treats a local save action as
author approval. There is no multiuser authentication.
