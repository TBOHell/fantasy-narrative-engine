# Fantasy Narrative Engine — Technical Design Specification v0.2
Date: 2026-12-27
Status: proposed technical design; not an implementation.
Decision authority: The user approved the Phase 31 product direction in response to the question about an independent fantasy world composer, optional storytelling and controlled randomization as the basis for technical design. That does not authorize code, a specific stack, integration, simulations, every Phase 31 proposed contract, or a particular interface. The user subsequently said "I think procedurally is the best," approving procedural-first, AI-independent core generation. AI assistance is not required or commissioned; consider separately in future. Other technical design choices below remain proposed unless specifically identified as approved. Prior master and design candidates remain preserved records.

## 0. Design target and boundaries

### 0.1 First product capability
Create, inspect, save, reopen, and develop a structured fictional world that may range from a small traditional human kingdom to an impossible mythic cosmology. The first end-to-end milestone is an original, edited world brief with stable world identities, accepted facts, typed relationships, a selected history, intentional mysteries and optionally a narrative view. It must support manual authoring, guided assembly, bounded randomization and alternatives. An author must be able to create a world with no civilization, gods, conflict, history of a particular place, or story when requested, or leave those questions genuinely open.

The engine must not require physical realism, objective moral hierarchy between peoples, combat balance or a universal dramatic progression. It should respect the world's selected rules and accurately disclose which implications it can check. Any supported extraordinary premise can be accepted as a qualitative assertion, including one whose causes are intentionally unknown. Absence of a validator for a novel premise is not a reason to invent false validation. The engine remains standalone without the existing realistic human city/civilization generator.

### 0.2 Product non-goals for first milestone
No continuous civilizational simulation; full global ecology, demographic, logistics or city-building model; solution of unrestricted logical paradox; exhaustive enumeration of all worlds; finished map rendering, novel-writing platform, game engine, database administration system; automated recreation of specific existing works; mandatory online connection or model inference as a dependency of procedural composition. The independent procedural core is approved; detailed packaging and deployment remain proposed. No performance target, hardware, actual runtime repository or development environment has been chosen. Do not assume alignment with the user's separate software projects or an existing city generator API.

### 0.3 Normative language
Within this candidate, MUST means a proposed acceptance condition if the design is approved; SHOULD indicates preferred behavior; MAY indicates supported optional behavior. Interpret as interface contracts, not claims of functioning software.

## 1. Architecture

### 1.1 Logical component boundaries
The seven responsibilities in the research remain. Implement as modules in a single process initially if environment and workload permit; this is a provisional recommendation. Cross-module calls use typed operations. No component except the canon commit boundary mutates accepted state.

| Module | Reads | Outputs | Explicitly not responsible for |
|---|---|---|---|
| Research catalog | Sources, observations, motif taxonomy | Evidence, analogies, citations, candidate pattern inspirations | Canon or truth of fictional worlds |
| Composition library | Versioned definitions, patterns, profiles, devices | Applicable pattern candidates and typed semantics | Automatically making claims true |
| Composer | Canon snapshot, command, selected library and policy | Proposal, view plan, no-op or structured failure | Persistence permission or changing accepted facts |
| Canon model/repository | Accepted snapshot, branch history, typed records | Stable references, query results, revision metadata | Deciding artistic quality |
| Validator/revision boundary | Candidate change set, applicable laws/constraints and current canon | Findings; atomic accepted revision when authorized | Scientific explanation for every fantasy premise |
| Presentation | Accepted records or explicitly labelled proposal/alternate, view policy | Briefs, narratives, reports, safe projection | Inventing canonical facts behind user's back |
| Optional elaboration port | Bounded request and context | External or locally authored detail proposal, assumptions, warnings | Global world authority, required infrastructure |

Composer adapters (procedural, optional model-assisted, author input) are proposal producers, not new canon authorities. Expose all of them through the same record contracts. The procedural initial engine must be usable with deterministic pattern catalog, selection and templates without a model. Future assistance may be considered separately. Creative quality requires human judgment in both cases.

### 1.2 Four logical graphs
| Graph | Record classes | Example relation | Separation |
|---|---|---|---|
| Evidence | Source, observation, motif, genre, interpretation | Work depicts motif | Does not establish facts in fictional project |
| Library | Type, predicate, role, pattern, profile, device | Pattern requires role; profile prefers family | Does not instantiate entities automatically |
| Canon | World, realm, entity, assertion, event, claim, law, constraint | Person practices magic; event precedes event | Authoritative for accepted branch and revision |
| Narrative | Thread, view, segment, selected assertion, attribution, audience disclosure | Segment presents event; view withholds assertion | Read-only projection or explicitly staged material |

A graph is a data/relationship model, a database is its persistence implementation, and a composition engine is behavior over that model. They are not interchangeable. Do not create four independent authoritative databases or replicate facts in each layer. The four layers have separate semantic namespaces and cross-reference immutable IDs and versions. Many-to-many and potentially n-ary connections are first-class. Use role-bearing event/relationship records for statements that cannot be expressed correctly with two endpoint entities.

### 1.3 Data flow and authority

Request -> parse explicit scope and policy -> read pinned canon/library revisions -> choose or bind patterns -> stage structured change set and/or view plan -> validate -> present review -> if authorized commit atomically -> render view.

Manual edit can bypass sampling. Read-only narration bypasses canon commit. Proposal rendering must label any proposed assertions; metadata and prose must refer to the same revision. A commit produces a new revision from a base revision; no composer may directly mutate accepted state, including an LLM adapter. All optional external elaborators route their result through the same gate.

### 1.4 Authority categories
- Author: selects or revises premises, constraints and authority. May authorize complete bounded drafts or remain entirely manual.
- Library definition: defines how to evaluate named pattern roles or typed predicates. A later revision cannot silently alter old committed meaning.
- Proposal producer: may suggest permitted new material or changes. No implicit accepted write.
- Validator/commit: enforces structure, scoped consistency and authority of operation. Does not decide whether high fantasy should be realistic.
- Narrative output: renders a selected projection; any new assertion must be separately proposed.
- Imported content: may retain its external identity and source but has no world authority until accepted.
These are logical roles, not a user account or permission framework design.

## 2. Domain record specification

### 2.1 Common conventions
IDs are stable opaque identifiers; names and labels are not IDs. Use namespaced type/predicate identifiers and immutable versions of their definitions. Each persisted record has record ID, schema version, provenance, lifecycle/revision reference, and owner namespace. A fictional world references one project, branch and accepted revision; identity remains stable across revisions and branches for inherited records. A branch is a writing alternative, not an in-fiction parallel plane unless explicitly represented as such. All references are resolved against the same branch/revision plus pinned definitions. Candidate records use provisional stable IDs allocated before commit; no collision with unrelated accepted IDs or silent replacement by same name.

Conceptual record schemas follow; exact serialization and SQL/graph schema not selected. Fields are typed; extension attributes allowed only with declared keys/types or as explicitly unchecked opaque annotations. A new type is not required to inherit any normative Earth property. No required diet, reproduction, class, nation, or linear age attached to every entity.

| Record | Core fields |
|---|---|
| Project | id, display name, premise/request, default view preferences, schema/library compatibility |
| Branch | id, project_id, parent_revision if any, head_revision, label |
| Revision | id, branch_id, parent_revision, committed_change_id, library_version pins, created metadata |
| Scope | kind (world, realm, region, entity, thread, view), referenced IDs, context and optional validity interval; only meaningful containment edges propagate policies |
| Entity | id, type references and traits, label, optional aliases, descriptive fields, provenance; existence is independent of having a label |
| Relation | id, predicate version, role assignments (subject/object or n-ary), typed qualifiers, scope, effective time, assertion/provenance |
| Assertion | id, proposition (predicate version + role/value bindings), polarity positive/negative, scope, temporal qualification, authority state, support refs |
| Claim | id, claimant/source, proposition or quotation/opaque description, asserted time, claimed effective time, belief/evidence state, disclosure policy; may link to contradictory claims |
| Reservation | id, question or property target, scope, author-resolution policy, knowledge/disclosure policy, status open/released, author provision |
| Constraint | id, target or predicate, scope, policy (require/forbid/lock/prefer/avoid/reserve), authority, immutable version, permitted operation |
| Realm | entity_id, topology model reference, time domain, scope relation, local law refs; descriptions may be qualitative and unchecked |
| Law | id, definition/version, applicability domain and conditions, bounded effect or invariant, protection/override links, optional opaque premise, time scope |
| Exception | id, referenced applicable law/default, precise scope/time, replacement effect, authorization, provenance |
| Event | id, participants by role, affected scope, temporal position, effects, cause/condition refs and evidence; timeline indexes |
| Timeline domain | id, time kind, unit/ordering semantics, optional mapping links, selected present-independent event relations |
| Thread | id, project/branch refs, scope, authoring intent, state (active, held, concluded, open-ended, proposed) |
| View | id, snapshot/proposal refs, target audience, perspective, selection, ordering, assertion access, disclosure policy, narrative state |
| Segment | id, view refs, selected events/claims, output content, voice, device refs, planned disclosure, proposed additions explicitly separated |
| Pattern | id/version, family and tags, roles, eligibility predicates, allowed effects, expansion cost/bounds, source refs, outputs |
| Device | id/version, artistic function, roles/preconditions, operation category, output/authority limits |
| Proposal | id, base revision, request id, provisional records, staged effects, read dependencies including absence tests, unresolved items, findings, output plan |
| Change set | id, base revision, intended scope, additions, supersessions, accepted subgroups, previous refs, protected invariants, authorization evidence |
| Provenance | actor/producer, operation, source references, selected pattern/device versions, actual inputs and records, generated/manual/imported distinction |
| Artifact | id, project revision/view/proposal, kind, payload reference or content, schema/format version, status, provenance |

A record must not represent epistemic states by overloading a bool. Entity existence, field applicability, existence of a claim, proposition polarity, uncertainty versus certainty, canon acceptance, and audience visibility are independent. Unspecified data should not appear as a negative assertion. Use explicit reserve and prohibition records rather than null values for intent. Evidence records linked to motifs are not fiction records and cannot be used as canon merely because their content resembles a generated scene.

### 2.2 Predicate registry
Each predicate definition has id/version; role types and cardinality; value type and unit if applicable; allowed scopes; temporal interpretation; optional incompatibility rules; possible derived relations and support requirements; direction and inverse if declared. Define whether the predicate is single-valued in the same applicable scope/time, multi-valued, or a qualified n-ary event. Do not assume transitivity or symmetry unless explicitly defined. Type checking should distinguish a known incompatible value from an unknown applicability.

Suggested small starter vocabulary (extend by definitions): identity, type membership, located_in, route_between (directed, condition, interval, transport mode), perceives, practices, can_perform, possesses, teaches, belongs_to, exchanges_with, regards_as, worships, claims_about, affects, caused_by, precedes, has_state, applies_in, explicitly_overrides, participates_in, derived_from, protected_by. Some are n-ary; a route may be an entity or record with its endpoints, one-way direction, opening schedule and access constraints. No implication that all mythic realms are connected or ordinary geometry is applicable.

A capability statement concerning magic, engineering or deity influence references its declared scope, mechanism (if known), effective interval, access and limitations (if known), without automatic balancing. A community membership relation does not establish individual skill. Species/body characteristics, cultural affiliations, institutions, beliefs, abilities, technologies and social treatment remain separate. Ability, power and narrative participation are separate. Food/weather/landscape relationships apply where law and selected ontology permit.

### 2.3 Propositional status and applicability
Evaluated query results: TRUE, FALSE (established compatible negative or logically entailed negation), UNKNOWN (not settled or insufficient evidence), NOT_APPLICABLE, CONFLICT (incompatible applicable commitments). UNCHECKED is a separate validation result for unsupported semantics, not a fictional truth value. A predicate test requires exact scope and relevant time; an accepted statement that someone made a claim proves the act of claiming, not its content.

Open-world behavior by default. A scoped survey may be declared complete for a specified collection, predicates and time, permitting limited closed-world inference only there. Do not use empty result sets as proof of global absence. A global prohibition is an authoring policy constraint on future additions in its scope, with separate negative assertion where appropriate. A lock protects the assertion/version and relevant policy, not every connected node.

### 2.4 Scope, time and law resolution
Resolve scope via explicit containment/applicability links: a region in realm can inherit declared default law; a realm geometrically adjacent to a second does not inherit that realm's laws. A scope may cross named realms only if specified. Multiple overlapping scopes may require explicit precedence. World-level non-overridable constraints cannot be bypassed by a more specific local default. Authorized exception points to actual overridable law and limited scope/time; if exception order ambiguous, flag rather than choose a hidden default. A premise can be opaque; store it, do not invent a formula.

Time domains: linear comparable with half-open interval [start,end), point occurrence, relative partial order, timeless, unaligned/unknown, optional explicitly represented recurrence. Compare values only in compatible domains or defined mappings. A story's presentation order is not event chronology. Event start/end and consequences are distinct. For a supported state property, derive intervals from explicitly accepted transition records and support refs, or preserve declared states; if later insertion invalidates a committed state, require an authorized compatible revision. Local material chronology can be detailed; a mythic age need not be assigned dates. An explicit future canonical event is future relative to chosen present, not determined by current wall-clock time. A prophecy may be a claim, not future canon.

### 2.5 Sample fictional records (illustrative, no executable format)
World W: Basin of the Long Silence. Realm R: human-scale basin; local ordinary falling rule. Realm U: inverted-distance underground domain; geometry opaque except explicitly linked wells. Creature E: vast nondivine being; can lift islands; participation in basin absent, reasons unspecified. Well A: route to U on stated condition. Reservation M: origin of well connection permanently unresolved (not merely hidden). Claim Q: a well-keeper believes it was made by an extinct order. Constraint G: no actual gods exist in W. Community C: human craft community having well custodians; unrelated to biological abilities.

| Query | Expected answer |
|---|---|
| Is an actual deity in world W allowed to be proposed as accepted fact? | No, policy G. |
| Does the well-keeper's belief prove the maker? | No; accepted claim can remain, M prevents objective commitment. |
| Does E need agriculture, a weakness, and an enemy? | Not implied. Relevant traits may remain unknown or inapplicable as defined. |
| Is the underground domain constrained by external Euclidean width? | Not established; opaque rule applies instead, consequences unchecked. |
| May a later story show a harvest at R? | Optional, if narrative authority and relevant material facts permit. |
| Does locking Well A require protecting all named locations? | No; protect explicit lock and actual dependencies. |

## 3. Durable persistence and revision

### 3.1 Provisional storage strategy
A relationship-rich graph representation is a product need; selecting a native graph storage engine is a distinct architectural choice. Candidate comparative design (not benchmarked):
| Candidate | Advantages | Costs/risks |
|---|---|---|
| Native property graph database | Typed edges, graph traversal language, inspectable graph queries | Need a suitable deployment, versioned assertions/proposals/history, qualified relations, transaction and backup design; validate exact licensing/version/features before picking |
| Embedded transactional relational DB with graph-shaped tables | Single local database and atomic changes; stable record IDs, explicit edges, indexes, recursive traversals; lower initial operational burden | Need implement graph query facade and traversal performance checks; not a native graph DB |
| Flat JSON/Markdown world files only | Human-readable interchange and easy manual authoring | Multi-record invariants, revision transactions, stale writes and scalable graph traversal difficult; poor sole authority for complex accepted canon |
| Separate document and graph databases | Independent optimized workloads | Risk of duplicated authority, cross-store partial updates and reconciliation complexity; defer absent evidence of need |

Official SQLite documentation supports using it as an application file/container with one writer at a time and recursive CTE graph queries [D1,D2]; its transaction mechanisms support atomic commit under documented assumptions [D3]. Neo4j's documentation describes property graph concepts including typed directional relationships [D4]. Neither source proves which is faster or better for this project. Recommendation for the first milestone if a local/single-author deployment is desired: embedded transactional storage with explicit relationship tables and graph query API, using a graph-shaped domain model so a native backend remains a later option. SQLite is a concrete candidate, not a user-approved final selection. A true native graph database is legitimate if native queries, scale or existing tooling justify it. Do not promise effortless backend replacement or make a permanent decision before environment and workload validation. Notably, the user requested a graph database; if native graph storage is an explicit requirement rather than graph relationships/queryability, revisit this choice before code.

### 3.2 Conceptual storage layout
One authoritative per-project accepted branch history. Repository can use global research/library read-only namespaces or separately versioned catalogs, but all canonical references store pinned meaning. Suggested collections/tables: project/branch/revision, versioned entities, versioned assertions & roles, claims, constraints/reservations, realms/laws, events/time order, definitions and immutable version references, changes/proposals, dependency/read sets, narrative views/artifacts, provenance. Build indexes over project+branch/revision visibility, IDs, predicate/role, source/target, scopes and temporal fields. Multiple role records support n-ary relations. Use explicit relation edges to traverse; graph visualization is a projection.

Simplest initial branch implementation: immutable revision delta log plus materialized current branch snapshot in the same transaction. Full snapshots at selected checkpoints are an alternative; do not prematurely optimize. Maintain branch ancestor and revision identity; only one canonical head per branch. A graph index or search index derived from accepted facts is rebuildable and never authoritative. Export portable versioned manifest and canonical records (plus referenced definition versions) to avoid locking user's authored data into selected storage. Rendered Markdown/readable artifact is an export or deliberate view of assertions, not an automatically authoritative write-back. Draft edits through import become structured proposed changes.

### 3.3 Atomic revision protocol
- On start of compose/edit, pin base head and library/predicate versions.
- Stage additions/revisions with provisional IDs, explicit read set including relevant queries where absence matters, expected record versions, accepted records to retain, effective time and scope.
- Validate structure, refs, policy, law/temporal conflicts and narrative disclosure if present. Distinguish errors, warnings and unchecked implications. Hard constraint unknown must remain unmet unless author deliberately changes requirement.
- On commit, open transaction; verify current head equals expected head. Simpler first rule: if any stale head, return STALE_BASE without any write. Revalidate/rebase via explicit request using current snapshot (can batch automatically only if an approved policy exists, and must validate again).
- Apply all intended accepted effects or none. Advance head and store revision, provenance, pinned definitions and dependency information in same transaction. Rollback on failure. Repeated commit with same operation id should return original accepted result, not duplicate event.
- Reopening does not regenerate lore. Reject/cancel proposal cannot affect canon. Save provisional draft metadata if useful, not accepted facts.
- Undo is explicit creation of a new revision restoring chosen prior state or new branch; retain history. Referenced ID may be retired without erasing past versions. No uncontrolled cascading deletion.

For future concurrent proposals, one writer at a time is enough if accepted commits are short. Do not hold a write transaction while generation or external tool runs. Bounded read snapshots must be coherent. Build dependency graph for actual supports, relevant negatives, rule applicability and temporal continuity; mere thematic links do not require cascading revision. A materialized view can lag only if explicitly labeled with revision and not used as canon authority. On restart check latest committed revision and incomplete proposals; recovery must never apply half a proposal. Backup/restore using storage-specific safe export/backup mechanism, not blindly copying an active multi-file storage state.

## 4. Composition engine and randomization

### 4.1 Request contract
A command envelope includes:
- operation_id, operation kind (compose, expand, vary, tell, propose_revision, hold, conclude, branch, accept, discard, query, export), project/branch and expected base revision;
- intent/artifact type, selected scope, inputs (explicit premise, optional prior entities, selected details, world profile or story focus), desired output granularity;
- author authority mode (read_only, propose, bounded_new_commit, explicit_revision/commit), allowed creation kinds and boundaries;
- requirements, prohibitions, locks, preferences, optional mystery reservations and missing property policy;
- library/pattern set version, random seed and sampling policy if relevant, work budget (candidate tries, expansion depth, max new elements, optional time/effort ceiling);
- output audience and disclosure (author-facing default only for author task, restricted for in-world output).

The input may originate in plain language, presets or a structured form. The core normalizes/validates the request before generation; never treat generated interpretation of ambiguity as authority to erase locked facts. A user instruction such as "no gods" becomes explicit exclusion in the specified scope if clear. "Only show the village without gods appearing" may instead be a view restriction. Ask if difference matters and unresolved. A read-only operation cannot be reinterpreted as a canon edit.

Outputs typed as: COMPLETE_PROPOSAL, COMPLETE_VIEW, COMMITTED (only accepted), COMPLETE_NO_ACTION, PARTIAL, EMPTY_POOL, NEEDS_PREREQUISITE, CONFLICT, STALE_BASE, UNSUPPORTED, EXHAUSTED, CANCELLED, ERROR; plus artifact, findings, retained protections, pending requirements, intended additions, selection trace, unresolved/reserved items and revision refs. COMPLETE_NO_ACTION must distinguish satisfaction of an optional/hold request from an unresolved mandatory choice. Status metadata alone never implies success of a failed expectation.

### 4.2 Pattern representation
A versioned pattern defines a bounded transformation. Minimum declarative contract:
- id/version, family, applicability tags, expected artifact/operation types, source reference/analogy;
- roles of typed existing/projected entities, optional roles, permissible creation, cardinality and scope;
- finite eligibility predicates over typed records, applicable law, authority and presence/negative tests;
- preferences/weight metadata, including separate eligibility restrictions;
- effect templates for bounded operations (add entity/assertion/claim/event, select view refs, propose a revision, create reservation only if authorized, hold or conclude). An operation NOT in the allowed set cannot be emitted.
- expected dependencies, declared costs/expansion bounds, completion and allowed omission outcomes.

Proposed first definition form is data-driven and reviewable, not arbitrary executable scripts embedded in motifs. A small expression evaluator can handle typed equality/presence/type tests, explicit negativity, qualifying scope/time and logical combinations using defined truth handling. Required positive guards succeed only for established true. A defined explicit negative guard does not succeed on unknown; optional guard may allow unknown only if precisely declared. No uncontrolled recursion, user-input execution or untrusted external code. Complex new operations MAY require reviewed trusted module code in a later release. Record exact version and evaluated bindings. Research content can inspire pattern creation, but library definitions are separately reviewed and tested. Avoid requiring a rule for every possible fictional object; novel opaque premise can first be hand-authored.

### 4.3 Selection and binding algorithm (informal specification, not code)
1. Validate request scope, authority and budget. Read selected snapshot and pinned pattern definitions. If operation read-only, select facts/view only; hold may simply return no-op. If manual, skip random selection.
2. Identify missing requested slots (not every missing record). Match patterns by result kind, relevant family, allowed scopes. Bind roles deterministically from eligible existing records or provisional entity creation only when permitted.
3. Filter impossible or unpermitted candidate effects. Track rejection reason; unknown needed guard produces missing prerequisite rather than false positive. Keep optional omissions.
4. If random selection requested, apply nonnegative weights after filtering. Use declared family/variant policy; define tie-order by stable IDs to make deterministic selection independent of iteration order. Zero sum => EMPTY_POOL or valid optional no-action. No hidden fallback uniform roll.
5. Instantiate chosen bounded effects in in-memory staging graph. Check local, dependent and cross-pattern conditions. Two individually valid proposals may conflict together.
6. Continue only while requested mandatory outputs remain or additional optional generation is authorized and useful. Honor attempt/depth/item/time budgets. Use bounded retry/rebind or alternate suggestions; no unbounded generation of parents, cities, conflicts or explanations to fulfill optional outputs. If stopped, preserve independent valid parts as separately reviewable proposals.
7. Evaluate combined changes against request and snapshot. Report hard failures with scope and referenced record IDs, separate artistic suggestions. Return structured proposal with actual result and relevant selections. Commit is separate.

Weights need not be fixed probabilities for world results. A two-stage family/variant policy changes distribution; record exact selection policy. Accept one or more author-specified outcomes even if rarely selected. Reroll targets only authorized scope, protects retained assertions and checks actual dependent effects. A reroll is an alternative proposal; never overwrites accepted history by itself. A whole-new-world delegated mode may create a complete bounded project in one accepted transaction, if scope is explicitly granted. A standard seed can help reproduce deterministic decisions only with fixed input/order, random algorithm/version, catalog version and budget; preserve actual accepted results always. No promise of reproducing nondeterministic prose or external model output merely from a seed.

### 4.4 Proposed generator modes
- Manual: typed premise/edits and validation, no forced generation.
- Guided: propose bounded requested aspects, ask only on authoritative ambiguity or conflict.
- Fully randomized draft: select from eligible families to requested scope, return reviewable result.
- Local reroll: replace selected unaccepted proposals or propose explicit authorized changes, preserve related locks.
- Novel premise: author or proposed producer adds an original qualitative declaration; preserve opaque law and mark unsupported implications.
- Narrative composition: sequence view devices, optional new events within permission; no reason to expand whole atlas.
- Pause/no action: satisfy deliberate abstention.

These modes are operation behaviors, not required UI pages. Requirements can use a small declarative first vocabulary while extension hooks accommodate future subjects and devices.

### 4.5 Example original operation contracts (illustrative)
PAT-WORLD-01 ordinary material locality: roles realm, region; preconditions material context selected or permitted; outputs local place and optionally human/community relation only if requested. No mandate to create a local history or antagonist.
PAT-WORLD-02 exceptional realm: roles new/existing realm, declared topology premise; outputs opaque extraordinary property, explicit scope and optional access route. No forced material explanation.
PAT-HIST-01 antecedent anchor: known structure required, historical interval and maker optional; if reservation protects origin, produce only an attributed claim or no action. If author requests established maker but protected, report conflict.
PAT-SOC-01 intercommunity relation: roles two existing/proposed communities and relationship kind; optional contact history. Checks relevant route or other contact precondition where needed. Outputs qualified alliance/trade/etc relation with local scope, no automatic hierarchy/species-level morality.
PAT-NARR-01 explicit reveal: requires view, occurrence/fact, audience access; output selected fact/discourse order/disclosure effect. Does not add world cause or event.
PAT-NARR-02 quiet scene: accepts held or gentle thread and optional scene/place; selects or proposes ordinary event where authorized, or rest. No requirement for threat.
PAT-NARR-03 traditional quest: requested conventional form, chosen participants and obstacle, permitted action/closure effects; can be local adventure; no forced genre shift.
PAT-VAR-01 local alternative: requested scope, locked set and optional author constraints; stage alternate replacement selection with affected dependencies, never commit by selecting.

The focused initial library may contain these and a few variants; count of available patterns is not an acceptance quality measure. Extend driven by failures of representative creative requests. Existing 63 narrative device concepts in Phase 26 are not code and need not all be implemented simultaneously.

## 5. Validation and narrative safety within the fictional model

### 5.1 Validation layers
| Layer | Proposed validator behavior | Example finding |
|---|---|---|
| Structural | IDs, type definitions, predicate roles, references, cardinality, permitted effect op | Unknown predicate version; malformed provisional role |
| Authority | Scope, requested operation, explicit reservations, exclusions and locks | Proposed maker violates protected unknown origin |
| Contextual | Predicate applicability, realm law scope, declared exceptions, time domains | Two incompatible effects overlap for same property |
| Dependency | Changes to premises, actual supports, absence test scope, affected declarations | Old proposal reads superseded bridge opening policy |
| Narrative and knowledge | Attribution, selected view, audience permission and disclosure policy | Omniscient author fact accidentally appears in limited journal |
| Request completeness | Required output/role/intent satisfied | Required northern realm absent after budget exhausted |
| Supported semantic coverage | Warn on opaque/unimplemented reasoning | Non-Euclidean layout retained but detailed distance inference unchecked |
| Artistic review | Separate human-oriented notes about pacing, form, genre adherence, variety | Named character unnecessary in requested atlas; advisory unless explicitly forbidden |

Findings include stable code, severity, affected scope/record refs, explanatory message, source constraint IDs, candidate operation and optional next actions. Proposed errors block acceptance. Warnings do not automatically rewrite content. An unknown hard requirement is not a passed requirement; an unchecked optional implication can persist with an explicit limitation. In a requested contradiction (deliberate paradox), support opaque exception description with restricted inference only, not global logical explosion. A validator can't claim that prose has no errors merely because the structured proposal passed.

### 5.2 Exact scoped compatibility examples
- Protected no-god exclusion + new objective deity: blocking policy violation. Attributed mythology can be accepted. Unclear deity classification is not automatically compatible; identify unresolved semantic classification if relevant to exclusion.
- Assertion: region A gravity ordinary; B inverted. No conflict because scopes distinct. A statement about falling direction in B governed by B, not default A. If both protected laws asserted in same scope/effective time and no declared override, conflict. A scoped exception can override only a designated overridable law and only where authorized.
- Fabled stair older than all documented events; author-undetermined maker. Proposed objective origin blocked by reservation. Legend can attribute it to unknown order without resolving it.
- A giant monster can destroy the world; no attack was selected. No contradiction and no missing conflict. If requested actual destruction without survivors, recorded event can establish extinction in affected scope; future perspectives in that society must respect time or explicitly be hypothetical, historical or observer outside scope.
- Technology age applies to selected group and period. A neighboring group can have other knowledge, laws and routes to access materials. Neither tech nor magical aptitude is universal species-level moral value or automatically applied to individuals.
- Time A disaster [300,305) with selected present 299: prospective established event, or foretelling if claim only. At 302 active; at 305 ended, effects may persist. An unaligned domain with no mapping reports noncomparable.
- Two accepted claims with incompatible beliefs are allowed; inconsistent objective statements under same applicable definition and interval are not automatically allowed. Do not convert objective facts into testimony just to avoid a conflict without authority.
- A narrator may mention vastness without assigning exact measurements. Qualitative extraordinary facts can coexist with unknown details. Do not add a matter/energy explanation when an explicit premise suffices.

### 5.3 Semantic integrity under extension
Extension definitions pin typed namespace and version; accepted records retain their old meanings. A new version changing incompatible predicate role types or cardinality is not an in-place reinterpretation. Provide migration proposal and affected record report, keep old branch and versions until accepted. Never silently reinterpret a stored culture/being from a new trope catalog. Cross-world import is a proposal; resolve duplicate labels by explicit identity mapping rather than merging automatically. Imported research associations are not automatically fictional canon. External data should be structurally validated (limits/types/references, no embedded executable instructions) and admitted only through proposal boundary. Source material provenance stays separate from author assertions.

### 5.4 Human-readable conflict output
For example:
- Request: relocate the tide stair.
- Blocked: Stair location is protected at Harbour A, and accepted crossing depends on it.
- Nothing changed in the world.
- Available actions: keep stair and reroll surroundings; explicitly propose changing the lock/route; create alternative branch.
A system should not force the author to inspect database operation logs, nor conceal the cause. This is proposed user-facing behavior; no screen arrangement committed.

## 6. Narrative and presentation contract

### 6.1 View compilation
Given a pinned world snapshot (or expressly labeled proposal) and view policy, build a permitted projection:
1. Select scope, perspective, time/order, artifact form, and allowed assertions/claims.
2. Resolve knowledge and disclosure policy of audience and narrator separately; an in-world claim is not made true because narrator repeats it.
3. Select or compose narrative devices. Distinguish events in world from discourse segments: one event may be narrated many ways, or hidden until later. A new event is a proposed change set; a narrative option without commitment is separate.
4. Compose output from eligible projections. If using an optional generative text producer, pass only the information permitted for that view where possible; avoid hidden details in the input itself. Postvalidate structured references and review newly introduced assertions. Do not promise perfect automated detection of all prose disclosures.
5. Store or export artifact with the world/view revision, attribution and whether it is canon-derived, proposed, hypothetical or intentionally fictional within fiction. If world later changes, show stale-reference indication or re-render only when requested; preserve original authored text as a version.

An author-facing atlas may include a secret true fact, while a public in-world journal cannot; permanent unknown is different from a secret and must never be filled by view generation. A view of a remembered event may change order, tone and detail, not actual time or identity. If a narration references a protected unknown origin, attribute beliefs rather than resolve it. Narrative generator must never obtain automatic write authority merely by making a scene more interesting.

### 6.2 Story state versus world state
The engine must support local closure: a world can outlive its narrative, and a narrative can end without solving all mysteries. An open-ended finished work is not incomplete. Thread state is a composition decision, not a global world state; an event can affect other stories only through accepted dependencies. A narrative pause does not freeze the world or imply a crisis happened offscreen. Device family concept from Phase 26 guides presentation; only selected subset needed to demonstrate first artifact. Separate atmosphere and theme from causal relationships. Default narrative pacing is not one fixed arc. The author may choose a standard hero cycle, restrained vignette, mythic legend, antiquarian account, episodic travel, domestic story, uncertainty, full tragedy or no story.

### 6.3 Content-generation architecture (procedural-first approved)
| Approach | Strength | Limitation |
|---|---|---|
| Structured procedural only | Inspectable eligibility, bounded repeatable choices, works without model or external service | Initial expressive vocabulary and prose can be narrow; author/library must expand it |
| Model-first, with validation | Flexible descriptions and unexpected semantic suggestions with little prewritten content | Model output can be inconsistent, not reproducibly identical, hard to constrain; stronger guardrail burden; requires model availability |
| Hybrid, procedural authority plus optional proposal/text assistance | Structured rules and persistent canon remain testable; optional assistant for new motifs, premises and prose | More interface boundaries; semantic suggestions still require authorization and review |

Approved: **procedural-first core**, no AI model dependency. The initial first milestone must run without a model. If future model assistance is separately approved, it remains optional and not authoritative, separate from local world's persistent canon. This preserves the user's explicit procedural randomization idea and manual editing; potential AI assistance can draft patterns, interpret plain-language requests, propose new original entities and relationships, or render views. A model may not set its own write permissions, execute unrestricted tools, modify schema, expand outside requested bounds or directly commit. Define input/output schema and validate all proposed effects. For prose, record accepted structural facts separately from creative descriptions, require review of substantive additions as needed. No guarantee of detecting all novel assertions in arbitrary text. Do not pick a specific LLM, cloud/local provider, agent framework or model requirement now. A human author and a purely procedural producer both use the same typed operations.

A hand-authored original sentence can say that the luminous fog smells of rain; if this is merely view texture, do not create a new global environmental rule. A generated new city or changed historical event is different. Offer author review for ambiguous substantial new content, not a mandatory prompt for every adjective.

## 7. Service/API-facing operations (transport-neutral; design only)

| Operation | Essential inputs | Outputs and guardrails |
|---|---|---|
| CreateDraft | New project request, profile, operation policy, budget | Draft world with IDs and requested scope, proposed constraints, findings |
| ReadWorld | Branch/revision, query, view permissions | Projection with exact revision, typed refs, uncertainty states; no writes |
| FindRelations | Snapshot, start IDs, predicates/types, scope/time, max hops/results, direction | Bounded edges/roles/results; cycles safe; no inferred lore |
| Compose | Command envelope, selected patterns/devices | Staged proposal or no-op/partial/failure, never unapproved commit |
| Validate | Proposal or selected snapshot, defined checks | Findings by severity/status and scope; no silent corrective write |
| Accept | Proposal ID, expected head and authorization, accepted coherent groups | New revision or structured failure atomically |
| RebaseProposal | Proposal ID, new expected head, selected policy | Newly staged proposal/validation with retained dependencies or conflict |
| Discard | Proposal ID, authorized discard | Draft status changed, no accepted modifications |
| Branch | Source revision, new branch intent | New branch referencing stable inherited IDs; no in-fiction effect |
| Render | Revision/proposal, view policy and form | Brief, story/chronicle etc with exact authority status |
| Reserve/Lock/Edit | Scoped reference, expected revision, requested policy/change | Proposal, explicit lock/prohibition; new revision only upon permission |
| ExtendLibrary | Authored typed versioned definition, validation | Candidate definition and impact report, no old canon rewrite |
| RequestElaboration | Scoped target, snapshot, applicable local premises and capabilities | External/local detail draft or unavailable result; no mandatory dependency |
| Export | Revision or artifact identity, portable schema format | Portable versioned data + readable brief; no implicit canon edits |
| Reopen | Project and branch id | Previously committed head/artifacts; no rerandomization |

Explicit operation id supports deduplication on retry. Scope is validated against branch selected; never use an entity ID from unrelated project in a different world without explicit staged import. API callers receive status and can decide next step; no uncontrolled retry loops. Higher-level commands may combine operations in a bounded authorized transaction; do not scatter authority through direct persistence calls.

### 7.1 Optional civic generator interface
Required request fields: target project/revision, region/settlement and time, accepted setting constraints, relevant inhabitants, applicable local material laws, regional relationships, allowed additions, locked facts and reserved questions, desired detail types, requested capability, operation id and effort budget. Candidate response: capability status, local proposal, explicit assumptions and caveats, imported records/reference mapping, warnings/conflicts/unresolved requirements and provenance. Preserve rich detail/result as its own artifact if needed. The integration MAY return "unsupported" or "not configured" cleanly. It MUST NOT be required for ordinary world composition; it cannot invalidate an impossible premise merely because the existing human generator assumes ordinary gravity or human metabolism. No live interface selected because actual generator implementation not inspected. Adapter ownership/identity/synchronization may need further architecture work once that tool is supplied.

### 7.2 User-facing vertical slice
1. Author chooses a premise/request or asks for random world.
2. Engine normalizes scope and policy, offers a coherent bounded proposal with compact explanation of what's fixed and still open.
3. Author accepts entire draft or selected coherent groups; accepted version can reopen.
4. Author selects a particular locality, being, event, relation or narrative thread and edits, locks, varies or asks for expansion.
5. If author requests a tale or account, create optional view of selected world with proposed new story events separately visible. An alternative can be previewed or branched. A static atlas needs no narrative thread.
6. Author stops; world remains usable and reopens without requiring ongoing generation.
Advanced graph explorer, relation filters, pattern editor, library search and conflict details should be inspectable but not prerequisite to ordinary work. Exact UI technology, desktop/web or CLI-first format remains a design decision. First validation workflow can be an inspectable test harness/CLI prototype plus human-readable brief; do not lock final UX from that testing tool.

## 8. Development sequence and proposed acceptance criteria

### 8.1 Build order, after genuine implementation approval
| Gate | Minimal scope | Evidence needed before next gate |
|---|---|---|
| G0 Technical foundation | Confirm target environment, storage/graph strategy, procedural/model boundary, project repo and language | Recorded approved or delegated design decisions, review representative fixture requests |
| G1 Domain and persistence | Records, registry, immutable revision IDs, proposal/commit, open/export, no generator required | Hand-authored original worlds persist/reopen, correct scope/truth/identity, failed write leaves head unchanged |
| G2 Validation | Structural, authority, compatible scoped laws, simple time ordering and actual dependency checks | Required conflicts blocked, explicit no-god/unknown tests, valid extraordinary premises accepted or unchecked correctly |
| G3 Bounded composer | Small world pattern catalog, role binding, weighted eligible sampling and no-op | Manual/fully random/guided create a world; no silent exclusions; exhausted attempts distinguished from impossibility |
| G4 Revision and variation | Local reroll, branch and rebase/commit, edit accepted premise | Lock protection, stale rejection, atomic change, independent thread states |
| G5 Presentation | Brief renderer, timeline/relationship views, small device library; optional narrative | Same world supports read-only story views without mutation; no plot required; explicit alternate proposal |
| G6 Creative and robustness review | Representative suite, human readability, variation survey planned, performance measurement | Demonstrate varied meaning, not only name swapping; no false claim of full genre coverage |
| G7 Optional expansion | More domain patterns and views; inspect existing civilization generator and actual API | Scoped elaboration preserves canon; standalone still runs without it |

Implement in narrow vertical slices. For G1 a small read/write repository and acceptance fixtures outweigh building giant taxonomy. Keep G2 and G3 narrow and add predicates/patterns when needed by representative requests. Do not build half of every module before demonstrating one working end-to-end path. G6 sampling is future evaluation of actual generator behavior, not a continuous civilization simulator; user currently does not authorize actual simulations or implementation. No gate is marked passed.

### 8.2 Candidate acceptance checklist
Use Phase 31's 24 static fixtures and map to tests. Add boundary expectations:
| ID | Proposed test | Pass condition |
|---|---|---|
| TD-01 | Persist and reopen manually created mythic world without city generator/model | Same accepted IDs, assertions, reservations and revision; no new generated fields |
| TD-02 | Rename one entity | References unchanged, only authorized label facts altered |
| TD-03 | Existential no-god exclusion plus testimony of divine founder | Claim admitted as claim; objective deity proposal blocked |
| TD-04 | Reserved unknown origin plus historical expansion | Truth stays unresolved; appropriate claim or conflict result |
| TD-05 | Accept impossible topology with explicitly scoped premise | No forced Earth check; unchecked inferences clearly labeled |
| TD-06 | Overlapping non-overridable contradictory laws | Specific blocking finding; accepted head unchanged |
| TD-07 | Distinct realm/time scopes | Independent compatible facts; no spurious global contradiction |
| TD-08 | Future, active, ended local disaster under linear timeline | Correct status at boundaries; durable effects not conflated |
| TD-09 | Optional choice empty or hold | Complete no-action only if no mandatory requirement unmet |
| TD-10 | Required choice all weights zero | Explicit empty-pool/partial outcome; no fallback random |
| TD-11 | Pattern search exhausted | Budget finding; no claim impossible |
| TD-12 | Same deterministic seed/input/catalog/order/algorithm | Same deterministic effect choices where specified; actual accepted result persisted |
| TD-13 | Stale proposal after unrelated or related accepted edit | Initial strict stale status unless successfully revalidated by rebase; no overwrite |
| TD-14 | Multi-effect transaction with one invalid effect | No accepted changes or partial new revision |
| TD-15 | Retry accepted commit operation id | Same commit receipt; no duplicated events or new revision |
| TD-16 | Local reroll around locked landmark | In-scope alternatives, protected facts unchanged |
| TD-17 | Branch a new ending | Original branch retains world/ending, alternative separate |
| TD-18 | Read-only narrative from limited view | Accepted canon digest unchanged; restricted structured facts excluded |
| TD-19 | Two threads use same world; end one | No forced convergence, no other thread advances |
| TD-20 | Story proposes previously nonexistent historical action | New action is proposed; world state unchanged until commit |
| TD-21 | Optional external elaborator missing | Independent world composer still useful; detailed request reports unavailable |
| TD-22 | Introduce new defined predicate or type | Existing pinned definitions retain meaning |
| TD-23 | Interruption during accepted commit and reopen | All or none of change group, previous history intact |
| TD-24 | Export/import canonical project | Stable IDs and accepted facts, definition versions, policy and provenance preserved; import validated |
| TD-25 | Cross-project reference or unrelated revision used | Reject or explicitly import/map as proposed; no silent merging |
| TD-26 | Unpermitted unknown effect from optional model adapter | Proposal refused; no direct writes |
| TD-27 | Independent qualitative views of same world: heroic, observational, gothic, atlas | Distinct intended experiences reviewed by human; same fixed canon preserved |

Acceptance conditions above are proposals; no tests implemented or executed. Broken prose coherence or disclosure should be investigated separately from canonical graph correctness. Best first pattern selection can remain small and use authored fixtures; provenance and stable IDs are more important than sheer number of entries.

### 8.3 Future evaluation design
Correctness: use fixture tests, deterministic property/invariant checks, stale/atomic/reopen recovery, scope law, time and explicit absence. Generation coverage: measure actual supported requested combinations, eligibility/failure classes, preference effect, structural variation, acceptance of conventional patterns and quiet worlds, lock safety. Human evaluation: can creators start and finish work without manually administering a graph, can perspectives stay legible, do noticeable differences carry artistic meaning, is deliberate mystery preserved? These are not a single fitness objective; high novelty is not inherently quality. Performance after representative project sizes known: measure operation latency, storage/reopen, bounded query expansion, memory, long-running proposal cancellation, commit transaction duration. No measurements or numerical performance promise yet.

## 9. Technical decisions requiring review

### 9.1 Accepted product direction versus provisional recommendations
Approved: standalone composer first; optional story and controlled randomization; future compatible civilization generator assistance; procedural-first independent core; technical design may proceed. Unchanged prior user constraints: no simulations for now, no required conventional realism or compulsory plot. Approved direction does not extend to every design claim below.

| Decision | Recommendation | Status |
|---|---|---|
| Architecture | Modular monolith initially, seven logical responsibilities | Proposed |
| Core generation | Procedural-first, independent of any model | Approved; optional assistance is deferred |
| Graph representation | Typed graph with distinct evidence/library/canon/narrative layers | Proposed technical contract preserving user graph requirement |
| Persistent backend | Evaluate embedded transactional graph-shaped storage for single-author local app vs native graph DB for explicit native graph need | Proposed conditional, not final |
| Concurrency/revision | Immutable branch revisions, validated atomic commit, stale strict first policy | Proposed |
| Tooling/language/UI | Choose based on intended environment and user's desired integration/use | Unresolved |
| Actual external generator | Standalone first, inspect existing system before adapter | Approved product direction; protocol proposed only |
| Extensibility | Versioned data-driven definitions, limited trusted extension modules later | Proposed |
| Story generation | Device/presentation selection plus optional event proposals under scope | Approved optional narrative direction, details proposed |
| Model use | No required model for core; optional assisted ideas/prose only if later approved | Model independence approved; model integration deferred |
| Initial artifact | Persistent editable world brief; optional narrative view | Approved product starting point |

### 9.2 What the user needs to decide next
Procedural-first is now approved. The engine's own structured graph, pattern selection, randomizer, presentation and canon rules must operate without an AI model. No AI assistance is required or commissioned. Optional assistance is deferred; it must not become a core dependency or authority. A 40-operation starter catalog and related bounded sampling design are in Fantasy_Narrative_Engine_Procedural_Design_Phases_33_36.md; those are specification candidates, not working patterns.

Next architectural question: when defining local storage, does the user's graph database goal demand a native graph database implementation, or a graph-based data/query model implemented using a dependable transactional store? Do not choose on their behalf if this is important. Confirm intended dev repo/environment and actual interface before implementation. Nothing in this specification authorizes changing or building existing other projects.

## 10. Documentation and evidence
This is a technical translation of the Phase 31 candidate and Phases 26–31 research, not another media survey. Source examples illustrate technical tradeoffs only. All pattern examples and tests are original and hand-authored; they are not generated samples, tested algorithms or performance results. The initial recommendation is deliberately conservative on deployment; workload, hardware, collaboration model, and programming ecosystem remain unverified.

[D1] SQLite, Appropriate Uses For SQLite. https://sqlite.org/whentouse.html (application file use and writer/concurrency tradeoffs).
[D2] SQLite, The WITH Clause. https://sqlite.org/lang_with.html (recursive CTEs, tree/graph traversal).
[D3] SQLite, Atomic Commit In SQLite. https://sqlite.org/atomiccommit.html (transaction mechanism and assumptions).
[D4] Neo4j, Graph Database Concepts. https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/ (labeled property graph roles and edges); What is a Graph Database, https://neo4j.com/docs/getting-started/graph-database/. Product comparison only, not an adoption recommendation or performance claim.
Project sources: Holistic Fantasy Worldbuilding Master Research Phase 36; Fantasy Narrative Engine Procedural Design Phases 33–36 (pattern catalog and storage tradeoff); Fantasy Narrative Engine Candidate Design Phase 31; Phases 27–31 Fantasy Narrative Composition Contracts; Phase 26 Narrative Craft, Devices and Creative Restraint; Fantasy Narrative Engine Professional Design Review. Previous research master remains historical evidence. This spec is candidate technical guidance pending technical choices and future implementation evidence.
