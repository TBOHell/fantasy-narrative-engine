# Phases 27–31 — Fantasy Narrative Composition Contracts and Research Closure
Date: 2026-12-27
Status: proposed design consolidation; theory only. No simulation, execution of generation patterns, software implementation, or inspection of the user's existing civilization generator.
Inputs: the cumulative Phase 26 master, the Phase 25 Candidate Specification, the Professional Design Review, and the Phase 26 device taxonomy. This supplement preserves the earlier research as historical evidence. Where the older civilization-first research differs from the narrative-first direction, this proposal follows the user's more recent instructions. It does not turn earlier proposed choices into approved architecture.

## Executive verdict
The project no longer primarily needs more motifs. It needs agreements on what a motif is permitted to do, what a world assertion means, what it means to generate an alternative, and when creation is finished. The 63 device concepts in Phase 26 are a start, not executable rules or a complete taxonomy. We propose a contract that can support mystery, quiet observational travel, traditional adventure, narrative-driven histories, destructive world events, heterogeneous realms, and optional detailed human civilization. The core mechanism must neither impose ordinary material realism nor treat arbitrary inconsistency as artistic freedom.

Five linked research phases are completed below: composition operations, weighted creative variation, authority/laws/time, usable authoring, and a final static review and decision gate. The proposed first product artifact is a persistent, editable world brief with optional independently composed narratives. This is a thin starting capability, not the ultimate product limit; a world does not need a story, a civilization or even inhabitants.

## Phase 27 — The compositional grammar

### 27.1 — Research evidence and inference
Emily Short's account of storylets describes modular narrative content activated by prerequisites and accompanied by effects [C1]. Such modules can be more composable than a single branching tree. Riedl and Young's narrative planning research uses character intentions alongside causal links to produce comprehensible action sequences [C2]. Grinblat and Bucklew describe the retrospective rationalization of already-selected historical events in Caves of Qud [C3]. These are distinct tools, not competing universal definitions of storytelling. A world brief is not required to be a goal-seeking character-action plan. A history may be constructed retrospectively without being presented in reverse order. A local story can use modular events without becoming a choice-driven interactive game. All three ideas offer optional compositional methods.

The important inference is that a unified engine should support several kinds of inference, composition direction and artifact rather than assume the beginning of creation always precedes the world. None of these studies establishes that an unrestricted fantasy composer has already been solved.

### 27.2 — Keep four kinds of graph distinct
The project began with a requirement for a graph database connecting fantasy themes, races (better modeled as species, ancestry, culture, and social classification when relevant), magic, history, subsistence, religion and geography. The graph is valuable, but not every edge has the same meaning.

| Graph or logical view | Node/edge examples | Authority and use |
|---|---|---|
| Research | Work, historical source, motif, genre, observed example; depicts, influenced_by, contrasts_with | Evidence and hypotheses about actual media, not assertions in fictional canon |
| Composition library | Pattern, profile, role, predicate, device, constraint; needs, supports, alternative_to | Reusable creative operations, eligibility and preferences |
| World canon | Realm, person, community, entity, location, event, law, claim; inhabits, precedes, observes, governs | Accepted facts about the selected fictional branch, qualified by scope and time |
| Narrative and knowledge | Thread, passage, audience, viewpoint, account, reveal, promise; selects, withholds, retells, juxtaposes | A presentation and creative plan, not a second world authority |

Store and connect them logically even if the eventual implementation uses one physical repository. A research association such as dwarves often depicted mining does not entail that all subterranean peoples mine, that an individual has a profession, or that a generated community has an extractive economy. A world-specific observation that a community lives underground does not establish any fact about its magic ability. An artistic analogy (divine radiance echoes a celebration) does not create a historical causal relationship. Record typed role and relationship qualifiers; disallow relationship promotion across graphs unless explicitly requested by a suitable pattern and authorized.

A catalogue may attach multiple meanings to one motif: a dragon can be an animal, sapient neighbor, divine symbol, dangerous opponent, person-shaped being or cosmological principle. These classifications may overlap if their properties are compatible; their existence is not automatically fixed by the trope taxon. Define classifications by relevant traits instead of preset moral/technological hierarchy. Magic and culture may be differently distributed across communities because of apprenticeship, proximity, institutions, inherited capacities, persecution or choices. Biological differences, if selected, should have explicit limited effects and not silently entail all social behavior.

### 27.3 — Direction of composition is selectable per task
| Mode | Input | Output | Typical handling of missing context |
|---|---|---|---|
| Premise-first | World under an endless ocean | Realm, rules, selected inhabitants and localities | Invent only necessary or relevant facts |
| Place-first | Hanging settlement or isolated isle | Landscapes, routes, optional social context | Keep unknown origins unless asked |
| History-first | End of a long empire | Selected antecedents, remains, successor cultures | Compose anchor events rather than daily simulation |
| Endpoint-first | A monument exists or a ferry is abandoned | Optional past explanations and evidence | Backfill only permitted causes; can choose no explanation |
| Entity-first | An indifferent continent-moving creature | Its relevant capabilities, relation to setting, optional encounters | No need for diet, enemies, balance or society unless applicable |
| Story-first | A journey of reconciliation | Participants, situation, complications or peaceful development | Propose only world additions required for the authorized experience |
| Theme-first | Memory, displacement, hospitality | Multiple distinct embodiments across places, laws or accounts | Thematic association not necessarily causal |
| Form-first | Atlas, folklore collection or oral chronicle | Entries and selected perspectives | No mandatory protagonist |
| Constraint-first | No gods, inhabited sky, ordinary weather below | Compatible local propositions and optional creative choices | Exclusions constrain future proposals |
| Discovery-first | Large unexplored region | Bounded suggestions, not a prefilled universe | Unexpanded space remains open |

Allow switching direction without globally rebuilding the world. A retrospective expansion might later motivate an event in a forward story; its origin might be hidden to the audience but known to the author. A theme might inspire laws but cannot automatically change them. A structure can stand without any prior explanation. A starting point is an operation intention, not the order in which underlying data must exist.

### 27.4 — Minimal reusable pattern contract
A pattern is not a prewritten story or a universal fact. It is a versioned, named operation with explicitly delimited effects. A binding is a specific assignment of roles to accepted references or permitted provisional references.

| Contract element | Proposed meaning |
|---|---|
| Identity/version | Stable pattern and immutable definition version referenced by generated material |
| Operation | Select, propose additions, create a claim, prepare view, revise explicitly, derive or no-op |
| Result kind | World, claim, history anchor, relationship, law, discourse unit, or other defined extension |
| Roles | Typed named positions, multiplicity, required/optional, may-new/must-existing, relationship restrictions |
| Scope | Branch, selected locality, time, realm, narrative thread or audience; exact effect boundary |
| Preconditions | Required true claims and explicit negative/knowledge tests; unknown not silently true or false |
| Eligibility | Hard exclusions, authoring policy, relevant topology/law, role suitability and locks |
| Preferences | Positive or zero sampling weights and optional artistic tendencies; never higher authority than eligibility |
| Outputs | Structured proposed changes, reused references, selected view, explicit intentional gaps |
| Dependencies | Assertion versions read, negative/absence conditions consulted, provisional roles, request policy and library version |
| Budget | Candidate attempts, expansion depth, new records, text effort or another bounded dimension |
| Outcomes | Proposal, adequate reuse, valid omission, unresolved required slot, conflict, exhausted, unavailable |
| Provenance | Research analogies, author inputs, actual selection and any externally generated content |

Role labels communicate what participates, not why a fact exists. An endpoint-first history with role structure MUST_EXIST, maker MAY_EXIST, and preservation of mystery may bind the structure and omit the maker. A pattern may specify a temporary proposed founder only when the author permits authorship expansion. Binding and validating a role do not create a fact. Scope, effects, and provenance exist even if a language model suggests a complete passage instead of a deterministic rule.

### 27.5 — Composing an operation (conceptual, not code)
1. Read the request and current project revision; identify artifact, scope, constraints and permitted authority.
2. Identify applicable patterns by intent and result kind. Use the research graph for suggestions, not proof.
3. Form candidate bindings from accepted facts and separately permitted new provisional entities. Evaluate predicates as true/false/undetermined/inapplicable when relevant; do not open a new plane purely to evade an exclusion.
4. Apply hard eligibility, then preferences. Optionally arrange candidates to satisfy a chosen artistic structure. A minimal implementation can pick a bounded set of eligible motifs and does not require a general-purpose planning solver.
5. Stage effects without modifying accepted canon. For each effect identify actor, affected fact and reason, and track dependencies.
6. Validate the combined result, including interactions of co-selected patterns. A pair can be separately valid and collectively inconsistent. A narration that exposes forbidden information is invalid even if its world effects are empty.
7. Resolve optional failures by skipping, rebinding or offering another direction; use a bounded alternative search when necessary and authorized. Never invent a rule change because search ran out.
8. Return the artifact and the intended state: complete, partial, alternate, or deliberately unchanged. New canon awaits acceptance unless the user gave explicit bounded commitment authority.

The process describes responsibilities, not a fixed pipeline that must always run. A read-only reframe need not generate world candidates. A manual edit may bypass random selection. A world may have only a handful of entities. A whole draft can be proposed in one interaction; users need not approve each role.

### 27.6 — Four representative patterns
All examples are hand-authored operation descriptions, not executed data.

**P-A: Encounter a tremendous but indifferent being.** Roles: perceiving observer (existing or proposed, optional in atlas mode), being with established great capacity, location or observation medium, perspective. Preconditions: route or visibility is consistent with selected realm laws; the author permits the encounter; no necessity for combat. Effects: propose a witnessed encounter if not already known, or select descriptive presentation only. Preserve the being's existing power and attitude. If unknown, do not invent motive as a precondition. Optional alternative: describe its distant presence without encounter. Failure: locked nonintervention specifically prohibits the required interaction or the route is forbidden. No compulsory counterforce.

**P-B: Explain a surviving ancient monument.** Roles: known monument, historical interval, optional builders, claims, evidence. Conditions: origin may be elaborated if proposed as objective fact; testimony can be offered without resolving reserved origin. Outputs: one of an established compatible antecedent proposal, an attributed local belief, alternative noncanonical hypotheses, or an intentionally unexplained feature. No default requirement for lost advanced civilization, divine builder, catastrophe or evil. Material construction and mythic manifestation are available approaches, conditioned by the chosen world.

**P-C: Establish a relationship between two communities of different species.** Roles: two communities, optional contact place/medium, relationship type, reasons, duration and witnesses. Eligibility: if contact is required, suitable contact exists or may be proposed; communities have no fixed morality derived from their species. Outputs: possible trade, hospitality, isolation, alliance, oppression, collaboration, competition, shared rituals or no known relation. If the request specifies historic inequality, describe mechanisms and affected groups rather than presenting unequal worth as a biological fact. No obligation to make conflict fair or erase asymmetry. Relationship status can change historically. A person's ability must not be inferred automatically from a society's dominant practice.

**P-D: Quiet continuation.** Roles: thread or viewpoint, optional familiar place/activity. Preconditions: continuation or rest is permitted; no required unresolved output is falsely reported as fulfilled. Effects: select or propose an ordinary scene, pause, omit uneventful time, reflect, or end without new events. The room, world and people still exist if not observed. A strong story may deliberately choose a confrontation instead; quiet is an eligible artistic operation, not a priority invariant.

### 27.7 — Device composition is not a universal arc
The device contract from Phase 26 can be represented with the same bounded effect structure, but a device can alter only narrative state. Example: mythic revelation can disclose an already established truth; creating the truth is a distinct world proposal. Scene -> pause -> summary is a possible composition of presentation operators, not an ordering of world events. An anthology can contain several unrelated threads. A classic heroic adventure may select a familiar beginning, challenge and victory on purpose. A story that begins with a climax might present its earlier causes later. An act structure is a selectable constraint.

For different forms, use a different measure of sufficient organization. A reference atlas needs coverage of requested areas; a traveler account may use route order; a domestic chronicle may use relationships and seasons; a romantic story may use emotional development; a mystery may need a chosen revelation schedule. For each, ask whether an operation adds desired value, not whether it increases plot complexity.

### 27.8 — Binding and effect pitfalls
Separate required role from optional existence. 'No founder named' does not establish no founder. 'No known interaction' does not establish there was no interaction. A graph search finds records, not necessarily every entity in the world. A motif does not enact a trope unless its effects are accepted. A failed narrative operation must identify the actual reason, not replace the selected story with a more convenient genre. An author-approved new premise may require revalidation of affected patterns, but does not justify rebuilding unrelated cosmology.

Candidate closure: the form of the pattern record, its staging sequence, and outcome classes resolve the professional review B1's design gap at a conceptual level. A representation and an actual evaluator are still required later. No technical implementation has been selected.

## Phase 28 — A randomizer with artistic freedom and semantic boundaries

### 28.1 — What randomness means
The request for every combination and a randomizer is not a requirement to enumerate a Cartesian product of every axis, nor to treat artistic directions as statistically independent. It is a requirement that authors be free to mix supported dimensions, see possibilities they would not have chosen themselves, and extend the library when a premise does not fit. A flat roll on a long list of tropes produces combinations, not automatically valuable worlds. Smith and Whitehead's expressive-range study of a platformer level generator emphasizes inspecting what styles and varieties it produces and how parameters affect them [C4]. Togelius and colleagues provide a broader taxonomy of search-based procedural generation [C5]. Our conclusion is that valid output and useful breadth must be tested separately; neither paper defines the distribution or artistic quality metric for our fantasy generator.

A world composer must distinguish selection policies from reality:
| Setting | Meaning | Example |
|---|---|---|
| Require | Must be true within requested scope | A large underground sea exists |
| Forbid | May not be established | No actual gods exist in this world |
| Lock | Preserve an existing selected assertion, relation or constraint | The origin of the sea is deliberately undetermined |
| Prefer | Tilt a choice but allow alternatives | Favor communal traditions |
| Avoid | Reduce selection tendency, not forbid | Reduce wars among candidate history anchors |
| Weight zero | Do not select a candidate in this run/specified sampling policy | Exclude the sea-monster pattern from this roll |
| Open | Author permits some degrees of invention | Generate additional local festivals |
| Reserve | Do not establish a particular answer | Keep maker of the Stone Lattice unresolved |
| Inapplicable | Property is not part of the entity's current ontology | Abstract time spirit has no biological diet |
| Unknown | Not established | Whether a remote settlement trades with another |

A lock is a protection around an already accepted record or instruction. To lock a missing answer, create an explicit reservation; locking an empty display field alone is ambiguous. A zero probability is not a canon negative assertion; a fact accepted earlier stays true. A preference not to include conflict applies to sampling or the selected work, not retroactively to the entire world's past. In a godless world religious beliefs, traditions and institutions may still exist; if the author separately forbids religion, obey that distinct constraint.

### 28.2 — Composition levels (independent where possible)
A meaningful world profile might select dimensions of existence (material, mythic, conceptual or heterogeneous); topology (ordinary planet, vast underground, suspended territory, planes, impossible adjacency); temporal organization; inhabitants and interaction; extraordinary capacities; magic accessibility and mechanisms; technology, material constraints and narrative scale; apocalypse status; religion and divine agency; tone and narrative form. These are neither a mandatory questionnaire nor a simple low-to-high slider.

Examples:
- A massive subterranean world with giant creatures may use low accessible magic and grounded social politics. The geography's ontology is mythic, its food practices can still be locally material.
- A low-spectacle society can have literal deities whose manifestations are generally calm and private.
- A post-catastrophe world may have cozy domestic stories, celebration, ordinary trade and highly advanced surviving machines. Ruins do not imply all societies forgot all technology.
- An impending apocalypse can be the central narrative, a background fear, an in-world false prophecy, a future established historical endpoint, or absent. These are different world/narrative states.
- A population of living mineral beings may have elaborate cultures without Earth-style metabolism, kinship or human professions; its properties require their own material or mythic premises.
- A human-only realm can be archetypal medieval romance or cosmically incomprehensible high fantasy; species count is not a fantasy level.
- A domain with abundant magic may use old craft techniques, advanced engineered systems, or both; magic does not force a specific technological age.

Conditional constraints are useful when they are explicit. A material creature needs whatever sustains it according to selected laws; it might consume food, absorb sunlight, rely on a place, or have another author-defined requirement. A symbolic entity might instead have no such requirement. Do not apply biological assumptions indiscriminately. A preference for medieval architecture may correlate with craft techniques, but cannot prevent an author who specifically requests advanced technology hidden behind traditional forms.

### 28.3 — Randomization strategy candidates
| Strategy | Strength | Risk and appropriate use |
|---|---|---|
| Uniform eligible choice | Easy to understand within a narrowly defined pool | Pool composition biases output; not uniform over worlds |
| Weighted eligible choice | Intentional preferences and creative direction | Highly weighted families may crowd out others |
| Family-first hierarchical choice | Reduces bias caused by one family having many variants | Family definitions overlap; not universal mathematical fairness |
| Joint constraint selection | Respects interdependence and unusual required combinations | Costly for large open-ended contexts; may need bounded search |
| Goal- or endpoint-directed choice | Efficient for requested story or historical anchor | Can turn every event into a utility-maximizing mechanism |
| Exploration/preset blend | Broad artistic range and legible starting points | Presets may become culturally narrow defaults |
| Local reroll | Useful creative control over one scope | Must protect structural dependencies and locks |
| Human or generative proposal | Can suggest novel content without predefined template | Requires review and same semantic authority contract |

Preliminary recommendation: a minimal hybrid of eligible family/variant choices and bounded validation, plus manual and optional assisted proposals. This is a logical behavior proposal, not selection of an algorithmic library, language model or solver. A family-first policy should be chosen only where the declared intent is family-balanced sampling, not assumed to be fair over final outputs. Multi-category patterns must avoid being counted repeatedly without policy. Some users want familiar genres weighted more often; provide that. Others choose unusual or unfamiliar patterns. Neither is inherently superior.

For a defined eligible finite pool, a simple weighted policy assigns relative probabilities w_i / sum(w) for nonnegative weights when the sum is positive. This equation describes a single local selection, not a guarantee about eventual generated worlds, because bindings, rejection, family selection, dependencies, stopping rules and later operations alter distributions. If all weights are zero, the sampler has no permitted candidate under that policy; ask or return a no-result, not uniform random. If an existing fact happens to have been selected with a weight now set to zero, preserve it unless the author explicitly revises it. No actual weight table is proposed as universal or calibrated.

### 28.4 — Scope and locality of randomness
Use a named variation scope: world premise, region, era, species traits, cultural practice, relationship, technology access, magical effect, narrative perspective, story ending, or visual presentation. Fields outside the scope remain fixed except if a separately reviewed dependent change is required. Example: reroll the ceremony that honors a mountain. The mountain, its physical condition and earlier accepted treaties remain unless the ceremony depends on them and the author explicitly allows revision. Replacing an entity label is different from replacing the entity. A random variation of an ending is a noncanonical proposal or authoring branch until accepted. Replacing an authoring branch does not create parallel universes in the lore.

Choose a deliberate amount of delegation. Three descriptive presets are adequate for exploring the concept: direct (author specifies and requests validation), collaborative (generate selected areas), and delegated (create a whole bounded draft). They are not mandatory buttons. Delegation is separate from canon-commit permission: a fully random draft may still require one bulk acceptance; alternatively a user can authorize immediate creation of a new, independent world. Never infer permission to alter a retained world from permission to randomize a new one. The author can always stop.

### 28.5 — Keep narrow failure semantics
- Optional no-op: no optional generation is selected or necessary. Success for a deliberate omission.
- Explicit absence: output positively retains a prohibition or established absence. Not a sampling failure.
- Empty pool: no eligible candidate or all candidates disabled. Explain scope and known constraints.
- Missing prerequisite: a required fact or binding is not known and cannot be supplied under permissions.
- Inconsistent: demonstrate a specific conflict under selected law and scope, not merely lack of a predefined motif.
- Budget exhausted: bounded effort did not find completion; no proof of impossibility.
- Unsupported: requested concept exceeds representation or operation capability. Permit a plain premise or hand-authored qualitative description if allowed; do not claim it was validated by unsupported machinery.
- Partial: return the useful independent portion if valid and clarify unsatisfied requirements; never disguise it as complete.
- Cancelled: no accepted change except any previously and explicitly committed work.

Do not repeat indefinitely, add a mysterious third party to satisfy unused roles, or silently weaken a religion prohibition. If a suitable predefined pattern is absent, an author may define a new premise or add a library entry; this is distinct from the tool guaranteeing every conceivable combination.

### 28.6 — Reproducibility versus exploration
The durable record of a chosen world is the accepted result, not a seed. Record the operation intention, accepted base revision, relevant library/pattern revisions, candidate policy and declared constraints, selection/acceptance trace sufficient to explain effects, and the generated result itself. Seed and deterministic generator version help reproduce some operations if their implementations and inputs are stable; external model outputs and evolving libraries may be nondeterministic. Do not promise bitwise reconstruction merely from a seed. A later library improvement must not reinterpret old accepted characters or cosmology without explicit migration. Provide a compact user-facing summary instead of requiring creators to inspect every candidate.

### 28.7 — Future evaluation design; not executed
Meaningful coverage asks which semantic designs appear, not how many possible strings, how many adjectives or how many random draws are theoretically possible. Later review use selected combinations and carefully defined axes per request. Measure exclusion compliance, lock preservation, failed-run rates classified by cause, structural repetition, changed preference effects, accepted no-op rates in contexts where valid, and example-level judgments of creative satisfaction. Separate qualitative artistic evaluation from automated semantic conformance. A name change is not meaningful variety on its own. A classic knightly tale is not a diversity failure if the chosen distribution favors it. A coherent calm world is not a failed dramatic story if calm was requested. A meaningful novel world can use few motifs.

No numerical thresholds, sampling results or probabilities of entire-world combinations are asserted here. Choose evaluation sample sizes and metrics only after a prototype and representative small library exist. The user's earlier request to avoid simulations remains in force. This phase addresses professional review B6 at the specification level.

## Phase 29 — Canon, world laws, history and revisions

### 29.1 — The contract for an assertion
The open-world assumption discussed in W3C's SKOS reference [C6] illustrates why absence of an assertion need not prove its negation. The SHACL recommendation [C7] illustrates separating validation conditions from data, with explicit results. Neither implies that RDF, OWL or SHACL should be adopted. Our engine's truth is authoring-relative and scope-qualified; we also need intentional exclusions, local completeness, mutable authoring revisions, fictional testimony and exceptions. A formalism selected later must accommodate these distinctions.

A world project has a durable identity and one or more authoring branches; every branch revision preserves its accepted assertions and its authoring policies. An assertion identifies subject, predicate, value or target, relevant realm/scope and effective interval or timeless/undated applicability. Predicate definitions specify allowed roles, types and, where necessary, cardinality, direction, exclusivity, inverses or implications. Avoid assuming all predicates single-valued or transitive; alliance, family, worship, ownership and perception have different semantics. A stable assertion identity or version may be needed for references. Record provenance and which derived statements depend on which assertions.

Conjunctions and n-ary events may use records rather than flattening every fact into an unqualified pair of vertices. Example: a seasonal land grant involves grantor, recipient, land, rule, start, duration, exceptions and evidence. Knowledge that the grant occurred differs from the legal effectiveness of its terms. Two communities can be allied for one purpose and opponents for another; requiring every social relationship to be a single exclusive label would destroy useful nuance.

| Dimension | Possible values | Example |
|---|---|---|
| Authoring lifecycle | Proposed, accepted, rejected, superseded | Draft founder not yet part of history |
| World assertion modality | Established positive/negative, intentionally undecided, not recorded | No divine beings vs no answer yet |
| Applicability | Applies, does not apply, unresolved | Does a place in a dream realm have ordinary seasons? |
| Scope | World, realm, region, entity, relation, interval | Human magic access does not apply to a conceptual entity |
| Temporal form | Dated, bounded interval, relative order, timeless, unaligned, unknown | A floating island's clock vs countryside calendar |
| Knowledge state | Known, believed, disputed, unknown, inaccessible | Pilgrim asserts the island is sacred |
| Disclosure state | Depending on audience/view/time: allowed, withheld, shown | Author knows a named maker, travelers do not |
| Constraint | Editable, protected, required, prohibited, reserved | No actual gods in the world |
| Derivation and provenance | Author input, accepted proposal, imported proposal, explicitly derived | Route usage depends on opening schedule |

These dimensions are not a single enum. A fact can be accepted and hidden; a belief can be accepted as a belief while its content is false or unknown; a mystery may have a protected unknown answer. Use explicit predicate-specific truth responses: established, disproved under scope, undetermined, inapplicable, or contradictory if inconsistent inputs conflict. An unchecked semantic capability is separate: engine cannot assess it. A claim's confidence belongs to that account, not automatically objective fact.

### 29.2 — Exact examples of absence, prohibition and knowledge
| Author request | Canon and policy | Allowed | Not allowed |
|---|---|---|---|
| No actual gods have ever existed | Universal scoped exclusion within named world and relevant history | Religions, temples, disputed myths, explicitly nongod magic | True deity as objective fact or reclassification as divine merely to satisfy a pattern |
| No currently active divine agents | Time-scoped negative assertion | Historical gods, absent gods, impersonal sacred laws | Objective current divine activity in protected scope |
| No gods in this story | Narrative selection restriction | Gods in background world canon if allowed; display can omit them | Revealing or depicting gods in selected story, according to precise restriction |
| Actual deity exists but no mortal knows | Positive hidden assertion plus knowledge policy | Author-facing reference; permitted revelation later if policy changes | Accidentally treating mortal beliefs as knowledge, disclosing via generated description |
| Unknown whether any gods exist | No committed existence or absence | In-world claims, compatible practices; propose answer only if authorized | Treating unknown as proven absence |
| Permanently unresolved origin | Explicit reserve over origin, even for author | Competing attributed legends, exploratory hypotheses marked noncanonical | Creating a secret correct explanation in accepted canon |
| No beings documented in canyon | Scoped completeness of a particular survey/record | Other evidence may be considered | Treating missing entry as universal absence |

A generation prohibition may be stronger or weaker than an ontological assertion, depending on the request. The statement 'don't generate gods' may mean this operation should avoid new gods, not that gods cannot exist in accepted material. Prefer interpreting a clear scoped request; if a distinction changes meaningful canon and cannot be inferred, ask once. In initial no-god world briefs distinguish deities from fantastical nondivine beings by the selected definitions; an intentionally unfathomable entity may remain unclassified, but not serve as disguised creation of something that meets the prohibited definition. If deity is deliberately undefined, do not rely on a validator making a confident negative classification.

### 29.3 — Scoped laws and exceptional premises
The high-fantasy engine must be internally coherent relative to authored premises without treating actual physics as universal. A law definition names its domain, predicate, effect, when it applies, and what authority may override it. Example: terrestrial water flows in the direction of ordinary gravity in one region; on a suspended land, falling follows a local directional rule; in an abstract realm, falling may be inapplicable. These are separate domains, not an error caused by comparing the island with Earth.

Proposed law precedence:
1. First resolve applicable scope and time; do not merge unrelated laws.
2. Explicit protected laws/constraints are non-overridable within their declared boundary without author-approved revision.
3. If two applicable laws are incompatible, a declared authorized override can replace a designated overridable default for its exact scope and interval.
4. More specific does not by itself override a protected premise or equally strong unrelated law. Record which default is overridden. If precedence or scope is indeterminate, report it.
5. If no applicable law establishes a property, mark it undetermined or unchecked rather than importing conventional physics from a hidden global baseline.

Illustration: accepted 'The Underfan cavern extends farther than the exterior mountain's measured width' is consistent with an explicitly exceptional geometric relationship; absent an established ordinary topology it is not known to be contradictory. It need not be assigned an engineering cause. If the user previously established that the cavern and mountain share an ordinary Euclidean embedding and the cavern is wholly contained within that mountain, the assertion may conflict with those commitments. Explain the conflict; offer a proposed localized exception, an authoring branch or different statement. Never secretly insert a portal.

A cosmic being's capacity to devastate an entire world is a fact about capacity, not a fact about desire or action. If the author wants the being to devastate the world, the event can occur with appropriate semantic effects; no automatic survivor civilization or balancing antagonist. If it does not care and has never acted upon the region, do not require motivation, historical intervention, or a resource calculation unless selected. Geography, weather and society might be affected by a deity through direct action, local rules, an environmental residue, major historical changes in land, cultural interpretation, or none at all. Record separately: actual causal influence, worship and claims. A godless culture can still attribute weather to unseen beings.

Validation outcomes are per assertion/operation and scope: compatible, compatible under an explicit scoped exception, underdetermined, inconsistent, inapplicable, or unchecked. Compatible does not mean scientifically feasible or aesthetically excellent. A model may support an opaque exceptional premise as a fact and still be unable to reason about every consequence. A logically contradictory fiction (an entity exists and does not exist in exactly the same sense, realm and time) is not simply an impossible-in-Earth premise; it needs explicit declaration and restricted interpretation. For a first design, preserve deliberate paradox as an opaque scoped premise whose inferences are limited. Do not claim general paraconsistent logic or permission for every unrelated assertion to become valid. This is one real future capability limit.

### 29.4 — Time and event semantics
A time model belongs to a realm or linked domain. Use comparable ordinal/datetime positions only when a shared ordering exists. For ordinary intervals, propose the half-open interval [start, end), meaning includes start, excludes end; a point occurrence is separately expressed. Exact calendar units can be defined later. Relative claims such as 'after the reign of A' are relationships of historical order and need not invent dates. A timeless realm has no before/after by default; an observer in the material realm may encounter it at an ordinary time, but that is the time of the encounter, not universal time for its inhabitants. Cyclic time requires a cycle or recurrence identity before comparing events. Incompatible or unaligned clocks must not be forced into one master timeline.

Event identity is stable; event occurrence, state effects, testimony, disclosure, and author revision are distinct. A storm begins at year 140, lasts until 144, and leaves a collapsed bridge. At selected year 139 it is future, 140–143 active in whole-year terms, 144 completed, and the bridge remains collapsed until a reconstruction or other state change. If the storm is an uncertain forecast rather than established, do not render it as canonical future. Its later narrative disclosure changes no physical state. Records of the storm from three witnesses refer to one event unless there is genuine uncertainty of identity.

Catastrophe needs independent axes for established/hypothetical/foretold, future/current/ended relative to selected present, affected domain, durable effects, and narrative relevance. Before/during/after a disaster may be simultaneous in different regions. Different groups experience different consequences. Post-apocalyptic does not establish extinction, uniform technological regression or an active continuing catastrophe; pre-apocalyptic can be a world, a narrative frame or a historical period. An established destructive event may actually end a society or world; do not automatically write recovery. A history can simply be peaceful, without statistically forced disaster or innovation.

For material histories, chronological constraints may be detailed; for mythical ages use selected anchors: the sky roof appeared before the first preserved account; a later society adopts a practice; centuries of ordinary stewardship need not be enumerated. A time loop can be selected as premise with explicit repeat identity and boundaries; unrestricted paradox remains beyond proposed initial reasoning. Known effects persist according to defined property transitions, where supported. If a historical insertion would invalidate a current accepted assertion (e.g., destroy a bridge that is documented standing later), require a compatible restoration, changed dating or explicit revision. Do not silently insert it and preserve an impossible state.

### 29.5 — Revision contract
A change set specifies target branch, base revision, operation, referenced versions, required absence/eligibility queries, proposed additions, revisions, supersessions and retained or protected facts, optional world/narrative separation, validation findings and provenance. Do not treat all changed records as independent. An accepted change set should be atomic as a coherent set: apply all intended effects together or none. Group unrelated valid proposals separately if partial acceptance is desired.

Write permissions:
- Read/tell: no world writes; compose a view from accepted material subject to permission and audience disclosure.
- Imagine: alternate proposals and hypothetical worlds, not accepted fact.
- Propose: new material in the requested bounded scope; preserve accepted material.
- Revise: deliberately modify specified accepted assertions with preview and explicit authority, checking affected dependent material.
- Commit: accept a staged set; may be bulk and delegated for a bounded new draft or specifically permitted expansion.
- Branch: preserve original branch and make a derived alternative; branching does not create an in-fiction universe.
- Reject/cancel: discard unaccepted proposals without changing canon.
- Archive/reopen: maintain accepted result and versions; retrieval should not itself generate new lore.

Before commitment, revalidate the proposal against the current branch state, including changed referenced facts, negative conditions and newly applicable scope rules. If an unrelated label changed, a proposal may still be relevant; if a relevant access rule changed, do not commit blindly. A newly disallowed maker or new divine exclusion invalidates a matching proposal prepared earlier. If stale but unaffected and revalidated, explain or handle it according to authorized policy; when a meaningful conflict remains, stop and request direction. Do not use graph adjacency alone as dependency: a connected location need not be affected by a renamed person. Distinguish hard derivation, temporal/state dependency, artistic theme, reference and optional narrative association. A scope revision rechecks facts whose eligibility depends on that scope; an unrelated property does not cause mass invalidation.

If submitted prose invents material incidental to the intended events, it is insufficient merely to designate all prose noncanonical or all prose authoritative. Capture intended assertions and review conflicting or unresolved references, including illustrative embellishment. Preserve the prose as an authored view when useful. Example: a narrator writes that a plaza is built of gold while accepted canon says ordinary limestone. A metaphor may be fine; an objective new assertion is not. The person who reports it can be mistaken if that interpretation fits the selected narration, but do not retroactively label a previously objective reliable assertion as testimony without author authority. A story can propose a new statue; the world does not contain that statue unless accepted.

### 29.7 — Static boundary checks proposed
| Case | Required result | Forbidden workaround |
|---|---|---|
| Ancient ruin reserved unknown, expansion asks why | Offer accounts/hypotheses without establishing answer, or explain reservation | Secret true builder |
| Infinite interior, ordinary exterior only | Preserve explicit exceptional premise; evaluate scoped law only | Forced external size calculation |
| Two locked contradictory assertions same scope and time | Report conflict including affected IDs/requirements | Magic exception silently added |
| Time-disjoint assertions | Preserve both if not otherwise inconsistent | False conflict from ignoring time |
| Witness contradicts objective event | Distinguish accepted testimony from objective event | Promote testimony or erase conflicting belief automatically |
| Future canonical catastrophe | Display future relative to selected present | Label currently active |
| Timeless entity observed locally | Record local observation time | Invent its lifetime from local clock |
| Stale proposed revision overlaps new lock | Revalidate and stop if inconsistent | Overwrite lock |
| Explicitly allowed local new scene | Stage related events/facts, retain rest | Rewrite history or require every detail to be approved separately |
| Proposal discarded | Original branch unchanged | Partial write through prose |
| Unsupported paradox | Preserve opaque premise and mark unchecked consequences | Claim full formal verification |

This resolves review B2/B3/B4/B5 in proposed contract form, not in a tested engine. Authority in fictional content is distinct from real software authorization; don't assume project collaboration or permissions infrastructure has been chosen. Selection of actual storage and runtime remains open.

## Phase 30 — Authoring without operating the database

### 30.1 — First useful artifact
The professional review C1/C2 proposes a structured world brief that reads like an ordinary creative document. Mixed-initiative co-creativity research by Liapis, Yannakakis and Alexopoulos [C8] considers interactions in which humans and computational systems contribute together rather than treating a generator as only a parameterized content machine. The research does not determine our UX. Our inference is that an effective authoring engine should let the creator move fluidly between explicit direction, delegated generation, review, edit, and stopping.

The proposed first useful artifact is a persistent world brief:
- Identity and name if relevant; premise or request.
- Selected artifact scope (one place or many realms), accepted definitions and author constraints.
- Entities, relationships and history anchors necessary for the requested world.
- Distinguish objective facts, attributed accounts, intentional gaps, and constraints.
- Optional narrative threads or passages with view and canon status.
- Useful exports or readable presentation; no GUI, map editor or renderer is assumed.
- Retained identities and revisions sufficient to revisit, expand, edit and branch without recreating the world.
- A concise explanation of actual open work, not a declaration that all conceivable lore must exist.

Completeness is request-relative. If the author requests an uninhabited impossible landscape and receives a coherent premise, topology and selected extraordinary phenomena, the artifact can be complete. No economy, gods, protagonists or apocalypse status need to be created, unless needed to express an explicit constraint. If the author asks for an illustrated atlas or a long novel, the initial artifact may not yet satisfy that larger request; do not claim completion merely because the brief exists. The first milestone is a narrow vertical slice, not a limit on the eventual engine.

### 30.2 — A language of direct editing
| Human instruction | Proposed underlying operation | User sees |
|---|---|---|
| Create me a random fantasy world | Compose a bounded new project with eligible selection and optional new facts | World brief, notable choices and intentional unknowns |
| Make it high fantasy, but no gods | Set mythic/world features as desired; apply deity exclusion | Legible description of fantasy direction and the exclusion |
| Keep the ancient tower, reroll everything in this district | Protect tower/assertions; vary selected district with dependency checks | Different district, unchanged protected tower; affected dependencies |
| I like this one | Commit chosen bounded proposal | Accepted world or addition |
| Try a darker story with these people | Branch or vary narrative view/arc within requested authority | Alternative passage or trajectory without rewriting existing events |
| Don't explain that thing | Reserve specified question or withhold in selected view | Marker of intentional mystery, not a missing field error |
| Why does this ruin exist? | Show accepted facts or propose permitted histories | Clear distinction of fact, witness account and hypothetical explanation |
| Let things be for now | Hold or conclude | Existing saved artifact remains available |
| Change the ancient empire's fall | Explicit revision proposal with dependencies | Preview of affected historical statements, choose accept/branch/cancel |
| Add realistic details to this human town | Optional external elaboration request with scoped context | Review returned local detail, no changes to distant cosmology |

A plain brief or natural-language request can resolve most controls at once; advanced controls remain optional. If the user explicitly chooses complete randomization, do not interrupt for routine creative details. Useful questions arise where interpretation materially changes the chosen world (e.g., whether gods cannot exist at all or merely do not appear in the story). Provide enough information to choose without exposing database or formal logic terminology.

Progressive disclosure:
- At first encounter, offer understandable scope, premise and delegation. A default can generate an editable draft rather than demand 40 sliders. Use few controls for relevant high-impact choices such as mythic scale, habitation, magic, divine presence, tone, desired history and material detail.
- Let the user select a particular feature to edit, protect, expand or vary.
- Show advanced axes, world laws, fine constraints, relationship dependencies and provenance on demand.
- In review, show additions, changes, retained locks, any deliberate omissions and meaningful unresolved issues. Do not list hundreds of internal comparisons in ordinary creative work.
- Keep the full logical graph inspectable where useful for advanced authors. Avoid making users manually build every edge. Narrative prose may use the same underlying references instead of duplicate independent descriptions.
- Preserve the work after stopping; do not regenerate on reopen or require users to rerun a random seed.

Suggested authoring loop: brief -> proposal -> read and review -> accept/adjust/branch/rest -> optional further exploration. A user may enter an existing world at any step. Direct manual authoring and read-only tasks should not be forced through a generation stage. This is a behavior flow, not a UI layout.

### 30.3 — Optional civilization elaboration
The user already built a historical human city/civilization generator. The narrative engine should not duplicate its subsistence simulation, professions, street-level granularity, economic or historical machinery merely to express a world. It can handle shallow, qualitative local context itself; detailed realistic generation is optional.

The interface proposal is an elaboration envelope:
| Request section | Meaning |
|---|---|
| Project/branch/revision | Identify referenced narrative canon without assuming shared database |
| Target | Specific realm, locality, time and scope |
| Established relevant facts | Known human inhabitants; geography; local weather; selected infrastructure, institutions, technologies |
| Applicable local laws | Material constraints if selected; extraordinary effect accepted as premise |
| Protected facts and permissions | Fixed features, allowed detail granularity, author-undetermined properties and excluded assumptions |
| Desired artifact | Town brief, structures, institutions, occupational or historical detail, other supported capability |
| Return | Proposed structured data or linked external artifact, declared assumptions, conflicts, unresolved requests and source references |

Incoming material is a proposal, not an authoritative rewrite of world law. If the existing generator assumes material gravity universally, do not give it an entire floating realm and ask it to assess the premise. Instead choose a human island locality whose local constraints are applicable, communicate extraordinary facts as boundary conditions if supported, or omit integration. An incompatible external output is inspectable and may remain outside accepted narrative canon. If the external tool has separate ownership of detailed material outputs, preserve its rich records rather than compressing them into untraceable prose; actual ownership and synchronization must be specified after inspecting the real system. No API, existing data format or performance has been assumed.

This respects both tools: a richly detailed realistic generator remains useful when called for grounded communities; a mythic world without material institutions can remain independent. Different regions in a world can use different depths of representation.

### 30.4 — A continuous authoring example (static)
Original setting: The Tracts of Duskwater. Author asks for a peaceful high-fantasy world with ordinary human agriculture in one region; enormous nonhuman organisms visible above rain clouds; a second realm reachable through some wells, but no known creator; great wonders, no current apocalypse; optional future stories. No requirement to generate a whole globe or establish a human species elsewhere.

Draft brief: The Low Basin is an ordinary watershed of villages and fields. Above it the enormous drifting organisms do not seem interested in the valley. Their movements are visible during clear nights. Some wells connect to far darker expanses where local rules of direction and distance differ. Ordinary wells remain ordinary. Well-builders observe rules about safe passage, but their explanations differ. The source of the connections remains author-undetermined. A trade path and several celebrations can be suggested if within creative permissions; no war, prophecy or obligation to investigate. Actual gods are not established; because the request did not explicitly exclude them, do not assume none exist.

The author accepts the brief, locks the basin and origin reservation, and requests an optional small story. An observer visits a market and notices cloth painted with shapes of the drifting beings. A craftworker describes an annual observance. The narrative may conclude with the traveler leaving; no compulsory cosmic revelation. The visit and any named craftworker can remain a narrative proposal until selected facts are accepted. A brief story does not generate the surviving history of all traditions.

Later, the author asks for a different arc: a heroic tale where a well passage fails and must be reopened. The engine can propose a local failure and repair without attributing the event to the indifferent beings. If accepted, this becomes one historical event affecting the selected location. A gothic variant can instead treat the well as feared without proving either account; it need not overwrite the previous arc.

Later still, the author requests realistic organization of one human village in the Low Basin. A bounded request can hand the human generator the selected material context and protected lore. No other region must be elaborated. If the generator cannot honor the constraints, retain the brief, and mark the requested detail unresolved.

The key test is continuity: each new operation changes only what it is permitted to, and the author experiences creation rather than administering a graph. These examples demonstrate design intent, not actual output from a running generator.

### 30.5 — Completion paths and human review
A world can be finished as an idea, a setting, a narrative collection, a historical atlas, or a source for a game or detailed local generator. It can also be left incomplete on purpose. Distinguish:
- Complete: requested scope met with declared constraints; unknowns remain allowed.
- Open-ended: selected artifact is complete, but future narrative/world development is intentionally available.
- Draft: unaccepted material remains, and can be retained as such.
- Partial: unmet requirements disclosed.
- Blocked: important decisions or incompatible constraints need author input.
- Stopped: user chooses no further operation.
None implies a world is objectively artistically perfect. A human reviewer should decide whether the result inspires creative work and whether the chosen form is satisfying. A generator should never relentlessly add content after a project is done.

The first artifact, workflow and delegation model are proposed responses to professional review C1/C2/C3/C4. They need approval before being treated as permanent product requirements.

## Phase 31 — Consolidated critical review and readiness gate

### 31.1 — Crosswalk to the user's research priorities
This table is a design coverage audit, not a new survey of each work or a claim that all permutations are implemented. Refer to the master for the earlier media and historical research.

| User priority | How current candidate addresses it | Remaining test/design need |
|---|---|---|
| Ancient Western myths, knights and dragons; pre-Tolkien, pre-D&D, pre-video-game differences | Research catalog preserves changing traditions and motifs; genre continuity and selected convention are legitimate | Verify source coverage and avoid collapsing ancient oral/mythic, medieval romance, literary fantasy, RPG fantasy into one genre |
| Tolkien, Redwall and literary fantasy | Independent world history, community practices, mythic scale and localized stories; no necessary human protagonist | Review variety of authored cultural and historical forms |
| Mainstream fantasy games including Skyrim and Diablo, Warhammer and Souls | Multiple cosmologies, religions, ancient orders, legendary disasters and environmental lore; ability to choose dramatic, bleak or open-world experiences | Develop original fixtures; no copies of existing game assets, map layouts or lore |
| Films and literary behind-the-scenes method | Multiple creative approaches, disclosure and presentation distinct from actual chronology | Targeted primary-source studies where useful; no claim of exhaustive creator access |
| Dinotopia and non-conflict-centered creation | Discovery, observation, cultural coexistence, professions, art, and peaceful narratives; model species and culture separately | Review convincing ordinary life and multiple forms without antagonist |
| Real historical events retold through fantasy | Research edge for verified inspiration or proposed analogy, separate from canon | Distinguish documented creator intention, interpretation, cultural memory and coincidental resemblance |
| Levels of fantasy and actual culture/history | Independent mythic extent, material constraints, tone, magic, technology, social structure and chronology | Evaluate low-magic impossible worlds and high-magic ordinary communities |
| Food, weather, geography | Scoped laws and entity applicability; optional local material elaboration | Validate local needs when selected; avoid human assumptions about abstract beings |
| Race, magic, power and treatment | Typed individuals, lineages/species, cultures, institutions, abilities and relationships; local access and learned practices | Review discrimination, hierarchy and agency without biological moral essentialism or forced combat balance |
| Ancient remains and advanced civilization | Endpoint-first histories; optional surviving/recovered knowledge, revision, claims and protected mystery | Validate provenance, no automatic vanished empire explanation |
| Technology and science versus magic | Independent mechanisms, access, institutions, capacity, and setting-specific law; ages per group not universal progression | Compose both coexistence and explicit replacement cases, including different group trajectories |
| Apocalypse before/during/after; Tolkien-era world-in-crisis interest | Time status separate from narrative, effects, belief, scope and uncertain futures; no forced recovery or plot | Test authoritative future, actual global ending, peaceful aftermath, conflicting prophecy |
| Deities and existence/absence | Actual agency, influence, capacities, claims, worship and explicit negative/unknown states | Validate divine geography, changing institutions, absence and secret deity without leaks |
| Giant structures, indifferent powerful creatures, planes | Expressive premises, heterogeneous laws, independent power/action, exceptional topology | Deliberate opacity, no hidden realism requirement, effect scope |
| Graph database and endless combination ambition | Four logical graphs, versioned semantics, extensible bounded patterns, conditional sampling | Data structure/runtime choice and extension contracts await implementation design |
| Already existing human civ generator | Standalone narrative engine; optional scoped elaboration | Need inspect actual supported interface before integration |
| Narrative freedom, restraint, randomizer | Device grammar, authoring controls, no-op, independent threads, conventional and disruptive modes | Evaluate with human reviewers; no objective universal artistry score |

### 31.2 — Original design fixture set for later acceptance (not executed)
A test case here states a small premise and observable expectations. No simulations, generator runs or empirical test results are represented.

| ID | Input/request | Expected behavior | Must not do |
|---|---|---|---|
| F-01 | A classic knightly tale with a chosen hostile dragon; fixed genre | Local adventure of selected type, meaningful ending if requested | Impose anti-trope reveal, connect to cosmic plot |
| F-02 | Ordinary village beneath an immense impossible sky geography, author permits slow reveal | Permit limited initial view; later disclose accepted premise | Rewrite earlier objective facts or force danger |
| F-03 | Two peaceful communities of different species sharing a festival | Compose routines and exchange, cultural details by chosen scope | Force oppression or declare fixed innate culture |
| F-04 | A world-ending power with explicitly indifferent disposition | Store power and nonparticipation independently | Add weakness or antagonist to balance it |
| F-05 | Unsparing cosmic ending of one realm, author requests no survivors | Canonical final event and appropriate loss | Invent survivor village or obligatory recovery |
| F-06 | A quiet society after a catastrophe that affected only a neighboring region | Correct regional history; allow flourishing social life | Treat the whole world as destroyed |
| F-07 | A godless society with many temples and stories of divinity | Facts about faith and claims, no true gods | Secret divine explanation |
| F-08 | Author knows a true deity; viewpoint is unaware | Author brief may refer, narrative cannot disclose | Hint hidden identity beyond allowed view |
| F-09 | Geometry explicitly permits enormous cavern; no maker established | Accept topology without conventional construction | Resolve origin or impose volume rule |
| F-10 | Timeless domain experienced through one material encounter | Separate local encounter and realm time | Invent globally dated internal lifespan |
| F-11 | Protected author-undetermined ruin origin; expand a later neighborhood | Neighborhood proposal; origin remains open | Objective builder smuggled in through festival |
| F-12 | Two societies with different magic and technology, trade and political rivalry possible | Record chosen abilities, access and relations separately | Infer one inferior moral worth or force equal power |
| F-13 | Local reroll of architectural practice while locks hold history | New local practice if eligible; meaningful dependencies surfaced | Unrelated era rewrite |
| F-14 | Narrative retelling as oral myth | New account/view with aligned event identities | Duplicate events as if happened twice |
| F-15 | Contradictory protected premises in same time/scope | Report actual conflict | Invent exception without permission |
| F-16 | Optional generation pool empty and requested quiet | Honest no-op, artifact complete if other requirements met | Silent relaxation or surprise conflict |
| F-17 | Required choice with all candidates zero-weight | Empty-policy result and possible alternatives | Uniform sampling despite policy |
| F-18 | Proposal staged before incompatible rule change | Revalidation exposes conflict, no commit | Stale overwrite |
| F-19 | New world brief with no inhabitants, external civ generator absent | Standalone complete brief at requested scope | Mandatory settlement |
| F-20 | Optional compatible human settlement detail | Bounded elaboration request; compatible returned proposals reviewed | Force tool into mythic domain or assume API |
| F-21 | User requests reframe as peaceful journal, existing objective events fixed | New view and pacing; no unauthorized world write | Undo wars from accepted history merely to achieve peaceful tone |
| F-22 | Creator asks for novel premise beyond validators | Preserve premise, flag unchecked aspects or unsupported operation | Claim full validated universality |
| F-23 | New family of patterns adds a novel predicate | Document semantics and extension; old accepted records retained | Reinterpret existing nodes with new meaning |
| F-24 | Two independent narratives in same locality; one ends, the other rests | Local closure and independent threads | Force convergence or sequel |

Use different suites for semantic fixtures, creative inspection and usability. Semantic conformance asks whether facts, scope and permissions are respected. Creative comparison asks whether settings differ meaningfully, using reviewers and requested style. Usability asks whether an author can start, change, accept and stop without managing the database. All three matter. Passing these static design descriptions is not proof that the implementation would pass corresponding tests.

### 31.3 — Professional review disposition
| Review issue | Proposed resolution | Disposition |
|---|---|---|
| B1 (P0) Pattern execution semantics | Phase 27 roles, scope, eligibility, effects, dependencies, bounded outcomes | Conceptual contract defined; representation/evaluator unimplemented |
| B2/B5 (P0) Canon and revision | Phase 29 independent status dimensions, protected absence, revisions, stale change revalidation, view boundary | Proposed contract defined; persistence and enforcement unimplemented |
| A1/A3/A4 (P0) Narrative grammar and restraint | Phase 26 library/contract and Phase 27 composition; no required plot | Proposed contract defined; actual sequencing and quality untested |
| C1/C2 (P0) First artifact and workflow | Phase 30 minimal world brief, optional view/story, direct editable flow | Proposed; requires product-owner approval |
| A2/A5 (P1) Artistic range | Phases 26 and 31 contrasting original cases | Hand-authored design fixtures only; no generated outputs |
| B3/B4 (P1) Scoped laws and history | Phase 29 scope/override, time and events | Bounded conceptual behavior defined; general paradox and comprehensive cross-realm physics deferred |
| B6 (P1) Randomizer | Phase 28 distinct controls, scoped operation and failure, variation evaluation plan | No sample weights calibrated; no algorithm selected or evaluated |
| R1 (P1) Guidance versus historical research | Current decision register below and companion candidate checkpoint | Proposed synthesis, not replacement of historical research |
| C5 (P2) Existing generator | Phase 30 elaboration envelope | Deferred until actual interface inspection and user authorization |
| Advanced library, planner, presentation and game export (P2) | Extensibility and multiple artistic forms retained | Deferred until vertical slice approved; not mandatory implementation dependencies |

### 31.4 — Current decision register (explicitly distinguish direction and proposal)
User-established directions:
- Independent fantasy narrative/world composition, working beside the realistic human civilization generator only where useful.
- Research before implementation; do not resume historical simulations at present.
- Many levels, subgenres, historical and mythological inspirations, and combinations with a randomizer.
- No automatic rejection of spectacular/impossible premises. Explore race/species/culture, magic and science, historical ages, power, deity existence and influence, geography, subsistence and weather as relationships that vary by world.
- Allow narrative devices, conventional and unusual outcomes, and room for a narrative to breathe.

Proposed design choices for approval (not established user decisions):
- Seven prior logical responsibilities remain; no new required service per graph or device family.
- Four logically distinct linked graphs; storage technology undecided.
- Versioned pattern and device contracts with scoped, staged changes and outcome semantics.
- Separate reality, testimony, authority, applicability, audience disclosure, and mystery.
- Scoped laws, bounded qualitative exceptions, local time; explicit opaque paradox support but no claim of comprehensive reasoning.
- Hybrid bounded eligible weighted composition; manual and optional assisted proposals.
- Initial acceptance artifact: an editable persistent world brief plus optional narrative view, created, varied, accepted, reopened and deliberately stopped.
- Initial development gates: minimal representation -> valid bounded composition -> versioned local revision -> meaningful variation and creative review; external elaboration later.

Unresolved choices for later design, not blocking research consolidation:
- Programming language, model or no model, database/graph implementation, UI form, deployment topology, actual adapter protocol, performance targets, export targets, runtime planning/search method, numerical randomizer defaults, format of source library, how to extend complex semantics.
- Exact definition of a deity or magic is a per-world/pattern ontology decision, not a universal classification to impose.
- Whether the user ultimately prioritizes atlas creation, writing, game development, or optional local civilizational detail beyond the initial artifact.
- How far to support unrestricted paradox, branching ontologies, non-linear temporality, and generated laws as executable expressions.

### 31.5 — Proposed acceptance gate and stopping point
The professional review's four P0 questions now have concrete written answers available for review. They are not implementation-ready proof. Further broad research without a new question would risk creating more conceptual machinery instead of improving usable design. A focused next design stage could turn the candidate into a minimal implementation plan, with exact representation, sample patterns, small acceptance fixtures and dependency order. This needs the user's direction because it crosses from theoretical research into committing a project shape and eventually actual code.

Recommended decision for the user: approve (or revise) the starting target of an independent world composer delivering an editable persistent world brief, with optional narrative composition and scoped, lock-preserving randomization. Defer the existing city generator's integration and simulation. If approved, the next step is a bounded implementation specification, not an immediate instruction to build or simulate. Do not assume approval for a programming stack, repository, interface, or integration. If the user wishes to remain in theory, pursue specific gaps rather than another unbounded phase cycle.

### 31.6 — Limitations and provenance
The claims about literature and systems use targeted retrieved creator writing, original papers or standards, with earlier master as context. This is not an exhaustive survey or systematic review. The numerical device count refers to the taxonomy in Phase 26 (63), not working rules. The examples and 24 fixtures above were devised by the report author and not generated or tested. The underlying data, civilizational simulation and previously reported historical defects were not re-executed or modified. The prior Phase 25 candidate remains a historical version. This revision consolidates proposed current behavior with no commitment to implementation or permanent requirements.

## References consulted for these phases
[C1] Emily Short (29 November 2019), Storylets: You Want Them. Creator's account of modular content prerequisites and effects. https://emshort.blog/2019/11/29/storylets-you-want-them/ (also retrieved in the November 2019 archive https://emshort.blog/2019/11/).
[C2] Mark O. Riedl and R. Michael Young (2010), Narrative Planning: Balancing Plot and Character. Journal of Artificial Intelligence Research 39, pp. 217–268. https://cs.uky.edu/~sgware/reading/papers/riedl2010narrative.pdf
[C3] Jason Grinblat and C. Brian Bucklew (2017), Subverting Historical Cause & Effect: Generation of Mythic Biographies in Caves of Qud. https://pcgworkshop.com/archive/grinblat2017subverting.pdf ; DOI 10.1145/3102071.3110574.
[C4] Gillian Smith and Jim Whitehead (2010), Analyzing the Expressive Range of a Level Generator. https://www.pcgworkshop.com/archive/smith2010analyzing.pdf
[C5] Julian Togelius, Georgios N. Yannakakis, Kenneth O. Stanley and Cameron Browne (2011), Search-Based Procedural Content Generation: A Taxonomy and Survey. IEEE Transactions on Computational Intelligence and AI in Games 3(3), pp. 172–186. https://course.ccs.neu.edu/cs5150f13/readings/togelius_sbpcg.pdf ; DOI 10.1109/TCIAIG.2011.2148116.
[C6] W3C (2009), SKOS Simple Knowledge Organization System Reference, especially §1.4–1.5, consistency, inference and open world assumption. https://www.w3.org/TR/skos-reference/
[C7] W3C (2017), Shapes Constraint Language (SHACL), especially §3 on validation and graphs. https://www.w3.org/TR/shacl/
[C8] Antonios Liapis, Georgios N. Yannakakis, Constantine Alexopoulos (2014), Mixed-Initiative Co-Creativity. https://antoniosliapis.com/papers/mixed_initiative_co-creativity.pdf
Earlier project research: Holistic Fantasy Worldbuilding Master Research Phase 26 (including preceding phases), Fantasy Narrative Engine Candidate Specification Phase 25, Fantasy Narrative Engine Professional Design Review, and Phase 26 Narrative Craft, Devices and Creative Restraint. The current checkpoint is a synthesis of those documents and these phases, subordinate to later explicit user choices.
