# Phase 38 — SQL foundation and procedural composition architecture

**Status:** working physical schema and tested storage-contract fixtures; candidate procedural specification, no production composer yet.  
**Decision lineage:** technical design v0.2, phases 33–36, ADR 001, and user request to make the SQL foundation. SQLite is the practical initial backend used for this work, not an irrevocable backend or stack decision. The historical graph and earlier simulations remain untouched.

## 1. The architectural decision

The engine is a world composer, not a civilization simulator and not a database-driven plot factory. Its job is to offer useful combinations of relationships and premises, with the creator controlling which become true. A world with real material constraints can use additional detailed systems; a world of symbolic dimensions can operate on explicit supernatural premises and deliberately leave implications unresolved. The optional realistic city engine is downstream, not the authority or prerequisite.

Keep the seven responsibilities from v0.2. Evidence inspires versioned library definitions; the composer reads those definitions and a pinned world snapshot; the validator examines a proposed change; the trusted repository seals a new revision only when authorized; presentation reads a chosen revision. A separate optional elaboration adapter can propose richer details but cannot write accepted canon. None requires an AI model, a native graph database, historical simulation, or a network connection.

| Logical graph | Physical tables | Meaning |
|---|---|---|
| Evidence | evidence_node, evidence_edge | Versioned research and interpretations; not fictional truth |
| Library | catalog_release, definition, predicate_role, definition_evidence | Reusable types, predicates, pattern definitions and devices; version pins |
| Canon | project, branch, proposal, revision, record_identity, record_snapshot, fact_role, record_link | Stable identities, scoped time and assertions, claims, author controls, revision history |
| Narrative | narrative_view, view_item | A saved presentation of one revision; does not change the world |

The research database in `research/data/` has a different purpose and schema. Do not open it with migration scripts, alter its original rows, import external protected media assets, or turn any research motif into a fact by default. Evidence ingestion is a later explicit mapping and provenance process.

### A concrete graph example

Example authored for this project: a basin contains a ruined stair; the stair leads into an impossible interior. A chronicler claims a builder, and the author wants the actual origin unsettled. One potential structure:

| Record | Meaning |
|---|---|
| realm: basin, realm: hollow | Distinct realm identities |
| scope: basin scope, scope: hollow scope | Separate applicability; no automatic mutual law inheritance |
| assertion: topology | realm=hollow; description=interior exceeds exterior; author-defined qualitative rule |
| assertion: route | origin=stair entrance; destination=hollow; condition=author-described |
| entity: stair | A monument, not a required builder, civilization or cause |
| claim: built_by | structure=stair; builder=concept of a claimed maker; attribution=local chronicler |
| reservation: origin | Open question, targets stair and built_by predicate |
| narrative view | An attributed legend and visible route; no new truth |

The graph structure and the direction of links are inspectable. The two realms can share a route without sharing dimensional rules. The existence of a concept, account, or deity-name does not imply the corresponding supernatural being exists. A `type.concept` record represents the idea or referent of a belief; only a separately accepted actual-being record and relevant facts affirm objective existence. The author can leave a god's existence undecided, establish an actual god, or forbid actual deity records in a designated scope. It is the human or semantic validator that applies that policy, not SQLite's row count.

## 2. Physical storage contract

### 2.1 One local authoritative database per initial project workspace

This candidate uses a complete snapshot per accepted revision. That deliberately favors auditable historical reads and a clear transaction boundary over delta encoding, temporal tables, mutable graph caches, or copy-on-write complexity. Identical stable IDs refer to the same identity within a project. Snapshot facts are immutable, including all role bindings and structural links. Forking a branch points to a sealed prior revision without copying records; its next accepted change creates an independent complete snapshot. The physical schema allows several projects in one database; deployment can initially keep them separate. A writing branch is not a fictional plane. The storage cost is approximately proportional to the number of saved records and revisions; the tradeoff has not been benchmarked. Later optimization must preserve stable query and revision semantics.

No type needs a name, power budget, species, culture, diet, oxygen, industrial age, moral status or enemy. A generic body is a validated, versioned object; it is not a place to hide implicit unchecked relationships. Important cross-record references belong in roles or links with composite foreign keys. JSON payloads are for type-specific attributes, finite policy and provenance, not arbitrary executable code. Body validation and exact data types beyond the SQL envelopes are application responsibilities.

### 2.2 Identity and semantics

All persistent identities use opaque project-scoped identifiers generated by the future repository; use stable IDs rather than names or row numbers. `record_identity` fixes coarse record kind. A snapshot pins exactly one catalog release. Every definition is addressed by release + definition ID + version; releases are immutable after sealing. A new release may redefine the same logical ID only with an explicit version policy. SQL protects pinned release semantics but does not check cross-release reuse of a version number or run a migration of fictional facts. The catalog publisher must reject accidental semantic reuse and explicitly revalidate any upgrade.

A predicate definition declares named roles, cardinalities, mode (record/scalar), and optional coarse target record kind. `fact_role` stores all bindings; a trade relation can be one n-ary fact with actor, partner, goods, and access condition, not four unrelated facts. Predicate direction, domain ontology, inverse, transitivity, quantity units, cross-fact cardinality, incompatibility, and exact scalar types require registered validators. No inference is implied by the generic relation graph. An assertion and an attributed claim both have explicit polarity, scope, time, and role bindings; only the former is an objective canon proposition. Actual truth evaluation returns TRUE, FALSE, UNKNOWN, NOT_APPLICABLE or CONFLICT; validation coverage (CHECKED/UNCHECKED) is a separate result. The current schema stores these ingredients. It does not implement general inference or truth evaluation.

### 2.3 Scopes, laws, chronology, and deliberate unknowns

Scopes attach to records. Directed `scope_parent` links mean explicit policy inheritance only; a route or nearby region is not implicitly a parent. Scope inheritance is a cycle-free, potentially multi-parent graph. Multiple applicable defaults can require author resolution; no hidden order based on insertion or proximity. Structural links can also describe anchored scopes, attributed claimants, event ordering, support, overrides and constraint targets. A future validator must enforce their detailed legal sources, targets and meanings. Only the scope-parent type/cycle invariant is relationally enforced here.

Tick intervals use [start,end), with nullable open bounds; a point stores a start, not an empty interval. Relative ordering has a named time domain and explicit precedence links; timeless and unspecified time do not masquerade as zero. Ticks from different domains cannot be compared unless a later explicit mapping exists. Domain kind compatibility and relative-order cycles are not yet validated. A real present, apocalypse before/during/after, continuing disaster, and residual effect are different interpretations of accepted facts tied to a selected present; a prophecy may be merely claimed. The catalog's illustrative catastrophe pattern records a phase supplied by the author, not a temporal simulator. A phase literal must be validated against domain/event timing before objective acceptance.

Use explicit records for:
- law: scoped qualitative or supported formal invariant, authority and override policy;
- exception: named law, limited scope/time, replacement premise, authority;
- constraint: require, forbid, lock, prefer, avoid; target property, type or record; scope and allowed operation;
- reservation: unsettled question, target predicate/record, release policy, disclosure restrictions.

The starter type system stores these envelopes and typed links. Semantic enforcement must be implemented before a composer writes accepted facts. A validator must treat lock and reservation as different: a lock preserves existing accepted material; a reservation prevents establishing a particular answer, even secretly, until authorized release. A lore claim may coexist with reservation or contrary objective assertion. Leave-open is not a question requiring a random answer. NOT_APPLICABLE is not a negative fact; no row is not proof of absence. A literal scalar false is not an absent semantic outcome. Avoid declaring globally all magic or biology operates alike.

### 2.4 Authority and atomic commit protocol

Trusted connections enable foreign_keys and recursive_triggers outside a transaction, check the setting, and reject unsupported schemas. No unrestricted SQL is exposed to optional agents, patterns, importers or templates. SQLite triggers are structural guard rails, not a security sandbox. A process with direct database write access could bypass them, and no authentication scheme is implemented. Migrations target new world databases only; the seed catalog is independent data, not schema version 2.

The intended operation for a subsequent revision (not a finished runtime):
1. Read a sealed branch head and a sealed catalog release; allocate an operation ID; build immutable proposal with base, normalized inputs, effects, findings, and trace. Manual and procedural sources both use the proposal boundary. No-op/partial/conflict proposals cannot commit directly. A permitted coherent subset is a new ready proposal, with its own recorded authority.
2. Acquire a trusted `BEGIN IMMEDIATE` transaction. Look up project+operation receipt first; if found, verify the requested identity and payload match and return the prior result, not an unrelated receipt. Check actual branch head and proposal release/base against the command.
3. Re-run required semantic checks against the pinned snapshot, effect-authority envelope, lock/mystery/prohibition constraints, typed definitions, and budget. Author approval is an external verified control, not a nonempty database string. If stale or invalid, abort; do not rebase silently.
4. Insert a new open revision tied to the same branch/current head/proposal. Insert identity rows for newly allocated IDs. Build the full desired snapshot (unchanged records plus accepted replacements, omitting authorized removals), then insert role bindings and links. Preserve existing versions in earlier snapshots. Deferred scope/time FKs allow arbitrary insertion order for those refs; roles and links are written after endpoints.
5. Seal the revision (minimum/maximum role cardinality and claim attribution checked), update branch head to its sealed direct child, and commit together. Any error rolls back all writes; every sealed revision from this trusted path has a corresponding accepted head advancement. Do not persist open canon revisions or views outside a single transaction. Branch initialization is the one genesis transaction, with a new root revision and a newly created head; new alternates fork existing sealed snapshots. Only one genesis per project.
6. Return receipt and render a projection labeled with exact revision and audience. A proposal preview is read-only and labeled proposed. Narrative views pin accepted revision; seal artifact and items together. The view compiler enforces disclosure, attribution, and grounded content before storing. SQL blocks presenting a claim item as fact, but does not read prose or check leakage in arbitrary artifact JSON.

An effect bundle and authorization reference are not verified against actual inserted rows by the SQL schema. That comparison is mandatory in the runtime transaction gate. Multiple independently validated effects may conflict together, so validate the combined resulting snapshot. Do not use general `INSERT OR REPLACE` or mutable accepted-row edits. A stale proposal remains inspectable, not automatically eligible for future commit. Idempotency uniqueness is enforced in storage; returning the matching receipt and detecting conflicting reuse are future service behavior.

### 2.5 Query interface and index strategy

See `schema/query_examples.sql`. Bind project and revision for each graph query. Assertions, attributed claims, and structural scopes have different accessors. Retrieve complete reified fact roles; graph visualizers may show fact nodes/role edges rather than inventing pairwise semantics. Traversal must be bounded in depth/work/results and return INCOMPLETE when capped; missing records in a capped query cannot establish absence. Scope query follows only explicit inheritance. Author-wide graph inspection and audience projection are different access scopes. Query filters on project/revision/kind/definition, scope, time, and role/link targets have initial indexes. Query plans and storage scale still require actual representative workloads; no performance claim.

## 3. Procedural engine contracts

### 3.1 Inputs and outputs

The creator can drive generation from high fantasy spectacle, a single quiet location, a culture, a historical endpoint, a deity's existence, an artistic motif, or a random brief. Do not impose a fixed global geography-to-conflict pipeline.

Input command (proposed serialized fields):
| Field | Meaning |
|---|---|
| operation_id, project_id, branch_id, base_revision_id | Idempotency and exact world state |
| catalog_release | Immutable available definitions |
| intent, scopes | Requested artifact, boundaries, and applicable domains |
| required_slots, optional_slots | Explicit tasks and already fulfilled slots; optional may remain open |
| hard policies, preferences, author inputs | Required, forbidden, locked, reserved, delegated, prefer/avoid; supplied text/values |
| seed, sampler_version | Replay inputs; optional author seed |
| limits | Caps for considered candidates, role binding work, emitted effects/new IDs, search depth, retries and cancellation |
| allowed_effects, commit_authority | What kinds of proposals are allowed and whether acceptance may occur (verified at gate) |

Output: ready proposal / partial / no-op / unresolved / conflict / budget exhausted / cancelled, with typed effects, findings, provenance, replay trace, unmet requirements, optional view plan and actual accepted receipt only on commit. Return true no-op for intentional hold or already fulfilled work, not for silently ignored mandatory tasks.

### 3.2 Data-driven library contract

`catalog/starter_catalog.json` and `schema/002_starter_catalog.sql` are *candidate*, versioned library assets. `catalog/build_seed.py` regenerates both deterministically. They contain 19 coarse type definitions, 15 n-ary/binary predicates, 13 original pattern contracts and one narrative device across eight families. None are copies of named fictional worlds. The previous 40 sketches remain the larger conceptual backlog; this is a bounded implementation subset, not 40 working patterns.

A pattern names its family, allowed intent, typed roles (existing/new/author_value), mandatory guard identifiers, ordered finite effects, express non-entailments, named failure behavior, and declared maximum effects/new record IDs. New roles create only provisional IDs. A dollar-prefixed placeholder resolves only a declared role or supplied value; no arbitrary evaluation, Python, SQL or scripts in pattern payloads. Effects emitted after binding inherit the command's explicit scope and authorized temporal qualification. A newly needed scope must itself be proposed. The interpreter must use an allowlist and reject unknown fields/handlers, missing roles, invalid arity, forbidden effects, and malformed scalar/record kinds. Guard results use explicit true/false/unknown/not applicable/unchecked; hard mandatory guards require true. Unknown/unchecked never silently authorize a constraint violation. For opaque premises allow a separate supported structural guard plus a labeled unchecked causal finding.

| Effect op | Future behavior |
|---|---|
| add_record | Allocate provisional identity and typed record, including law, constraint or reservation envelopes |
| add_assertion | Propose objective fact with named bindings and polarity |
| add_claim | Propose attributed account, not objective truth |
| add_link | Propose a typed structural link between staged or accepted records |
| select_view | Stage a presentation selection only, never canon |
| hold | Deliberately leave optional material or already-satisfied output as-is |

Guard names in the catalog are symbolic contracts; no guard evaluator or interpreter ships in this phase. The static tests check references, required role bindings, effect limits and SQL seed equivalence. They do not establish semantic validity of composed worlds. A pattern can be valid as a design without being executable yet.

### 3.3 Selection order and replay

A deterministic initial algorithm candidate (not a calibrated randomizer):
1. Normalize request and partition into slots. Resolve required existing facts, identify reservations/locks, pin exact catalog and input hashes. Choose task order explicitly (not all axes).
2. Enumerate bounded eligible family -> pattern -> role bindings. Reject unsupported intents/guard outcomes/hard constraints before weighted selection; distinguish unavailable definitions from contradiction. A preferred family must not overrule a required world fact.
3. Choose among **eligible families** by explicit nonnegative integer weights, then patterns within chosen family by declared weights, then a stable-sorted set or bounded search of bindings. This prevents the number of nearly identical variants from automatically determining family probability. Zero weight means disabled; zero total is a typed empty-pool result. Uniform weighted selection over eligible options is not uniform over worlds.
4. Resolve templates in stable order, allocate staged IDs, apply to an in-memory/transaction-local candidate graph. Check effects and combined snapshot. Limited alternatives on failure; no guarantee finite search proves impossibility. Required unsatisfied slot produces findings; optional slot may yield hold. Separate trace why from narrative prose.
5. Preserve staged output and dependencies; return and stop when requested scope is satisfied. The creator can accept, edit, lock, selectively reroll, make a branch, or stop. Local rerolls may modify only authorized scoped records, and preserve dependencies/locks/reservations. No world-wide cascade merely because a seed changed.

For cross-runtime deterministic replay use an explicit versioned algorithm, for example SHA-256 counter streams keyed by canonical seed, operation/slot identity and sampler version. Encode strings length-prefixed in UTF-8, counter as unsigned 64-bit big-endian; derive independent streams per stable slot/stage. Convert a digest into an unsigned integer and use rejection sampling to obtain a bounded unbiased integer before mapping via cumulative integer weights. Cap attempts and report exhaustion. Persist normalized request, pinned catalog and base, ordered candidate IDs/keys and weights, chosen indices, algorithm and any retry/skip reasons, actual effect payload (including assigned IDs) and provenance. This is a candidate algorithm, not implemented or proven; before implementation pin exact canonical serialization, seed grammar, domain separation, ID allocation and test vectors. Persist actual results, since no seed guarantees replay on changed library or input. Do not select arbitrary random prose or IDs at commit time.

### 3.4 High fantasy without automatic extinction

The same engine supports material, mythic and mixed worlds by scope, not one low-to-high realism slider. Distinguish extraordinary capacity from action, intent, reach and relevance. Giants, powerful beings, divine indifference, floating geography, impossible subterranean interiors, layered planes, and timeless domains may be stated outright. If the author asks for an explanation, select a compatible premise, law, surviving artifact, tradition or claim. Do not add a weakness, great war, ancient advanced empire, crop shortage, technological parity or cosmic purpose merely because one seems usual or physically plausible. Check declared constraints, preserve unspecified causal consequences, make unchecked issues visible. No Earth assumptions apply globally. A region of ordinary weather and food production can coexist with a plane that has neither. Species/body, culture, tradition, learned abilities, institutions, ownership, access and treatment are independent axes; no inherent moral or advancement ladder.

The starter patterns include distinct historical origin reservation, catastrophe phase, attributed builder account, deity-absence policy, creature capacity and indifference, technique access, unequal treatment and resource/weather dependence. Narrative observation selects a view without automatically adding a plot. No pattern is allowed to infer real worlds from research examples. Author controls decide which slots to instantiate, not a mandatory conflict score.

## 4. Validation, verification, and remaining work

### 4.1 What the database can and cannot enforce

| Enforced in this schema | Still needed in application |
|---|---|
| Composite project/revision keys, endpoint FKs, immutable sealed snapshots | Compare identical operation requests; authorization, scope of proposal effects, matching committed effect bundle |
| Catalog pinning and append-only releases | Version reuse policy, body/predicate definitions, semantic constraints and extension validation |
| Scoped assertion vs claim categories and attribution | Truth query, contradictions, applicability, explicit absence, mystery and deity prohibition policies |
| Role modes, coarse target kinds, cardinalities | Refined role types, scalar units, cross-fact cardinalities, weights, interpreter |
| Point/interval shape and time-domain references | Time-domain compatibility, explicit mappings, chronology/relative-order checks |
| Scope-parent type and cycle checks | Law applicability, overlapping scopes, precedence, override validation, finite traversal budget |
| Sealed direct-child head advancement, stale base and unique operation keys | Full transactional service, branch/revision copy protocol, permission, controlled import/export, backup/recovery |
| Claim item may not appear as objective fact | Audience policy, actual prose truthfulness, permitted disclosure, narrative templates |

Structural unit tests use tiny original, fixed hand-authored data, including a claim with an uncertain referent, alternate branch, cycle checks, stale proposal, and reopen/rollback. This is database verification, not civilizational simulation, narrative quality testing, random generation, or fantasy history sampling. Run from repo root:

```sh
python -m unittest discover -s tests -v
```

For an entirely new empty DB (do not point this code at the archived SQLite or a populated file):
```python
import sqlite3
from pathlib import Path
p = Path("new-world.sqlite")
with p.open("xb"):  # fail if path already exists
    pass
with sqlite3.connect(p) as c:
    for script in ("001_initial.sql", "002_starter_catalog.sql"):
        c.executescript((Path("schema") / script).read_text())
    assert c.execute("PRAGMA foreign_key_check").fetchall() == []
```

Seed registration is separate from schema install. An interrupted seed operation leaves a valid schema without the catalog; diagnose and retry seed on that fresh schema, not the migration. Connection setup on every connection is required. Tested using SQLite 3.55.0 and Python standard-library sqlite3; earlier versions are not tested here. Generated columns, STRICT tables, JSON functions and deferred FKs are required. No production deployment, performance benchmark, GUI, world generator, or existing-city integration is implied.

### 4.2 Next implementation order (conditional, deliberately small)

1. Build a thin trusted SQLite repository and service with atomic create/load/branch/manual edit, revision receipts, explicit import/export envelope and reference validation. Preserve this schema candidate; adjust through versioned migrations rather than changing deployed data silently.
2. Define actual typed body schemas and implement minimum semantic rules: scoped no-god policy, locks/reservations, polarity/claim distinction, explicit law scope/override and linear time comparisons. Preserve unknowns. Test both allowed impossible premises and blocking explicit contradictions. No forced conflict/plot.
3. Implement allowlisted pattern interpreter plus replayable bounded weighted sampler for minimum 13-pattern catalog, with read-only narrative projection and scoped reroll. Add executable acceptance tests for eligibility, unfilled mandatory request, conflict, deterministic trace, quiet world, local variation, and no AI/adapter.
4. Extend the library based on actual authoring workflows, not raw trope count. The remaining 40-sketch catalog and research graph are source material for future original definitions. Keep expressive creative range, ability to author custom definitions, and human judgment of resulting worlds as evaluation objectives, not optimize novelty.
5. Only after the end-to-end path works, inspect actual city/civilization generator interface if requested. A failed or absent elaborator cannot block independent mythic world composition.

This phase selects SQLite as the initial runnable schema target and Python's standard library for tests/catalog generation. Runtime language/framework, UI and deployment remain open. The schema uses snapshot copies rather than delta/event sourcing; change only with evidence. A production engine is not declared complete and historical simulation code is not used as its runtime.

## Reference and continuity

- Project: technical design v0.2, Phases 33–36 procedural design, ADR 001 (embedded SQL), Phase 26 narrative craft, professional design review. Prior source files remain preserved.
- SQLite official documentation: [Foreign key support](https://sqlite.org/foreignkeys.html), [PRAGMA foreign_keys and foreign_key_check](https://sqlite.org/pragma.html), [STRICT tables](https://sqlite.org/stricttables.html), [JSON functions](https://sqlite.org/json1.html), [transactions](https://sqlite.org/lang_transaction.html), [WITH clause](https://sqlite.org/lang_with.html). These document database mechanisms, not validation of fantasy-world reasoning.
