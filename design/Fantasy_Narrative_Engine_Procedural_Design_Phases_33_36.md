# Fantasy Narrative Engine — Procedural Design and Starter Pattern Catalog
Phases 33–36, 2026-12-27
Status: technical design supplement to Technical Design v0.1. The user explicitly said that procedurally is the best after discussing whether the engine should be independently capable of generating complete fantasy worlds. Record procedural-first, AI-independent generation as the approved core direction. AI assistance is neither required nor commissioned, and may be considered separately in the future. Nothing here authorizes implementation, simulation, a particular storage backend or integration. "Proposed" below denotes technical contracts for review, not verified functionality.

## Executive result
Phase 33 converts the broad ontology to data definitions; Phase 34 describes a bounded deterministic composition process and controlled randomizer; Phase 35 defines a compact, original starter content catalog and worked static world briefs; Phase 36 evaluates physical graph persistence, identifies the development gate, and separates approved principles from remaining technical choices. This is not runnable code or generation output. The content catalog is a contract-level seed, not a claim of expressive completeness.

## Phase 33 — Data-driven creative machinery

### 33.1 Four distinct assets: concepts, facts, operations, renderings
The worldbuilding research is a source of possibilities, not a collection of mandatory premises. Example: historical settlements frequently exploit navigable waterways, whereas a floating monastery may have no ground or farming. A motif involving a lost city can inspire architecture, narrative discovery, political memory, magical relics, or entirely unexplained scenery. Each possibility becomes a typed operation with local authority, not a universal fact about ruins.

| Asset | Example | Authority |
|---|---|---|
| Evidence/concept | Ancient monumental construction; mythic giant; divine withdrawal | Research and comparative evidence only |
| Ontological definition | Realm; person; community; structure; ability; route; deity; belief; event | Specifies what may be represented and related, not existence |
| Pattern | Establish ruin as evidence of an abandoned settlement; allow a different origin or none | Propose effects when compatible |
| Device | Reframe the ruin through a mistaken local legend | Select or stage a view/account |
| Variant/profile | High mythic extent with low public magic; isolated communities; contemplative form | Selection weighting/requirements only, never canon automatically |
| Canon record | This stair exists before all surviving records; its maker is reserved unknown | Authoritative within accepted branch/scope |
| Rendering | Description or atlas entry | Presentation of accepted/proposed facts and accounts; not accepted objective lore unless explicit |

A large database of links does not generate on its own; the procedural engine executes defined operations and stores accepted effects. A pattern may prompt a creator to manually author new definitions instead of pretending a finite grammar can anticipate all fantasy concepts. It should be possible to add a new custom entity type, relationship or pattern without wholesale recoding or falsifying earlier canon. Initial support is a bounded typed core, with extension beyond it subject to compatibility/validation.

### 33.2 A minimal vocabulary of creative domains
These are conceptual domain partitions for search and catalog organization. They are not rigid inheritance classes or required sections of every world.
| Domain | Possible axes | Important relationships |
|---|---|---|
| Reality | Material, symbolic, dream, conceptual, layered, impossible | Applies law; contains; manifests in; access |
| Geography | Land/water, atmospheric, subterranean, vertical, planar, living, artificial | Bounded by; connected to; observed from; traversed through |
| Time/history | Linear, relative, cyclic, unaligned, timeless | Before/after; event affects region; account recalls occurrence |
| People/creatures | Biological, constructed, spiritual, conceptual, other; species, person, community | Inhabits; practices; belongs; learns; possesses capability |
| Needs/environment | Metabolism if applicable; weather, resource or magical dependence | Sustained by; transforms; limits access; exposed to |
| Culture and institutions | Practices, tradition, occupation, worship, custom, affiliation, exchange | Observes; governs; transmits; trades; treats |
| Magic/technology | Technique, innate capacity, science, craft, artifact, inherited infrastructure | Access; ability; mechanism; effects; knowledge transfer |
| Divinity and myth | Active, absent, latent, hidden, disputed, non-existent, symbolic | Influences; worships; believes; attributes; creates |
| Power/agency | Capacity, intent, interest, indifference, restriction, act | Can cause versus actually caused; chooses; avoids |
| Legacy/apocalypse | Monument, invention, abandonment, collapse, restoration, prosperity | Built by if known; reused; damaged; survives; ends |
| Narrative/discourse | Scene, atmosphere, genre convention, conflict, discovery, quiet, closure | Shows; withholds; remembers; proposes new event |

A realm may have unusual topology and ordinary local physics; one civilization may farm real food while another does not consume matter. Avoid labels that globally entail social institutions, racial morality, magic access, food requirements, environmental behavior or fixed historical progression. A creature may be sapient or not; a culture may span species and a species may encompass many distinct cultures. A fantastically powerful being with no known motivation is a valid premise. A deity's existence and its cultural influence are separate assertions.

### 33.3 Axis sets and tri-state author controls
Each profile is a versioned collection of optional dimensions with selections or weights; it is not a fixed universe recipe. Multi-dimensional choices include inhabitation, metaphysical scope, geography, reachable world, degree of known causal explanation, ritual and divine agency, material detailing, technological access, presence/type/relevance of crisis, history density, narrative tone/form/scale, independent character focus. A slider that increases mythic scale must not also increase average spell frequency or disaster unless the selected profile explicitly jointly prefers them. A grounded local culture in a mythic universe is valid.

Control policies:
- Require: named output/property must be satisfied.
- Prohibit: scoped fact/type/effect must not be established; may coexist with in-world belief in it.
- Prefer/avoid: sampling preference over eligible candidates; not world truth.
- Reserve: do not establish named answer, including secret correct answer if author-undetermined.
- Lock: preserve accepted assertion/record version or explicit constraint.
- Leave open: no forced choice or fill.
- Delegate: explicitly permit a bounded choice/operation; may still stage before acceptance.
- View restriction: only suppress or allow disclosure for the named presentation, not rewrite the world.

A selected "no gods" scope must use a defined deity classification, not infer that any strong being is a god or evade the exclusion by labeling it differently. If the scope is just one narrative, gods elsewhere are not necessarily prohibited. Similarly "no apocalypse" can refer to a period, world history, or present plot. If ambiguous in a way that affects accepted facts, clarify or leave unresolved; do not silently choose an irreversible interpretation. The default stance is open-world, not filling every axis with yes/no.

### 33.4 Proposed declarative pattern definition contract
Pattern ID/version; name; family and tags; allowed artifact intents; required and optional role bindings; eligible source for each binding (accepted record, permitted provisional record, supplied author input); scope bound; required facts, explicit negative tests, temporal/applicability guards; optional weights; finite effect templates; dependency/support descriptors; explicit failure outcomes; budget costs/expansion boundaries; provenance/analogy. A profile may select or require pattern families; only an authorized operation can write a change into proposal. Define a closed vocabulary of effect categories initially: add entity, assertion, attributed claim, event, scoped law, association, reserve (only when asked or delegated), select existing view, stage narrative event, request revision, intentional no-op. Rule templates never directly update accepted canon. A newly registered effect category is an implementation change, not a freely executable line of author text.

Predicates: type/role membership, scope overlap, has declared attribute, known value equality/inequality, explicitly absent, applies-in, supported order and permitted operation. A comparison with unknown returns unknown, not false. Use result kind separate from guard truth. In a first evaluator require guards marked mandatory to evaluate true; if false reject with reason, if unknown stop or bind a different permitted prerequisite. If the designer explicitly permits unknown, define that condition in the guard (for example, allow a mystery to remain undecided). Unsupported semantic inference is not proof of contradiction or satisfiability. Do not execute arbitrary scripts stored in the catalog. Richer patterns may later use reviewed trusted code, but do not assume general automated proof of literary truth.

Each operation must specify the result and exact maximum new entities/records (or declared finite budget) when instantiated. Multiple effects must be validated together. Author can accept meaningful coherent groups; candidate creation alone is not world truth.

### 33.5 Illustrative non-runnable pattern record
The following describes a data file shape, not an implemented DSL, schema or generator. Symbolic references bind to project records or authorized provisional identities. Values are intentionally not yet assigned universal default weights.
    
    id: world.topology.impossible_interior
    definition_version: 1
    family: topology
    artifact_intents: [world_brief, realm_expansion]
    roles:
      exterior: existing_or_permitted_new_location
      interior: permitted_new_or_existing_realm
      passage: optional_existing_or_permitted_new_connection
    mandatory_guards:
      - permits_extraordinary_topology(scope)
      - relevant_laws_do_not_forbid_declared_premise(scope)
      - allowed_new_facts(scope)
    proposed_effects:
      - establish explicit exceptional_topology(interior)
      - record relation_to_exterior(interior, exterior)
      - optionally propose passage if requested and permitted
    does_not_establish:
      - ordinary shared embedding
      - a builder or creator
      - inhabitation
      - food, resource needs, exact metrics
    validates:
      - protected laws and scope
      - explicit access if proposed
      - preserve existing origin reservation
    optional_failure: no_addition
    required_failure: unresolved_or_conflict_with_explanation
    bounds: finite role creations and bounded effects
    provenance: original worldbuilding composition contract

Notice the negative distinctions: not establishing a builder is not asserting that no builder ever existed. Lack of a traversal route is not evidence that a portal must be invented. The proposed effect is a qualitative topology law if no comparable quantitative model is defined. Do not imply detailed physics were checked. An existing locked ordinary Euclidean containment premise can conflict; state the conflict and allow a separate authorized revision/exception. No automatic change in laws because the user requests an impossible feature outside conventional physics.

### 33.6 Human-readable naming and text
A procedural core can render world briefs without model inference by generating structured summaries, names from an authorized original name library or combinatorial naming definitions, and template-driven descriptions. Use placeholder labels where names are intentionally unset or generation lacks an appropriate lexicon. No name is required to represent a realm or anonymized people. Avoid repurposing existing franchise names. Distinguish profile labels and rendered language from world property logic. Narrative text is optional; use fact- and view-bound templates, grammars, authored fragments and typed composition devices. Templates cannot directly write world canon; new world facts must be proposed. This can produce complete artifacts relative to requested scope, but cannot guarantee the richness of free-form literature, cultural authenticity or originality on every roll. Author editing and library expansion are necessary. Future AI assistance is a separate decision, not required for naming, views, editing, selection or persistence.

## Phase 34 — How the randomizer actually composes worlds

### 34.1 Choose the task, then the direction
Permit bottom-up, endpoint-first, outside-in, inside-out, culture-first, character-first, history-first or appearance-first, and forms without plot. A special request need not run through a universal geography -> species -> civilization -> conflict pipeline. The generation plan contains requested slots, allowed optional dimensions, retained assertions and resource limits. Existing world elements may satisfy requested slots without creating duplicates. A creator describing a single strange object does not request generation of its civilization, maker, and 2,000 years of history unless specified.

Operational examples:
| Request | First required output | Optional direction |
|---|---|---|
| Completely random fantasy world | Bounded premise and world scope | Choose a profile/axes, then compose requested brief |
| High fantasy, very little commonly practiced magic | Distinct topology/mystic extent and observed access facts | People/weather/history only as requested |
| Ruined metropolis whose origin is a mystery | Structure/region and protected question | Attributed testimony or later exploration |
| A quiet year in a named place | Read-only view or permitted everyday scenes | No new crisis, world expansion or ending required |
| A world presently ending | Named catastrophe and scoped temporal/effect assertions | No recovery required; other plot optional |
| Revise one kingdom's age of engineering | Scoped proposal respecting existing knowledge/access and history | Propose related institutions/remaining ruins, if authorized |
| New untethered plane | Plane with qualitative properties | No connection to existing planes unless selected |

Do not equate random with selecting every slot. Absence, unspecified, deliberately unknown and not applicable are each distinct eligible outputs in suitable contexts. A fully random new-world command can authorize a bounded draft with no interruption; it does not authorize changes to older accepted worlds.

### 34.2 Sampling policy
A candidate is a particular pattern version with valid role bindings and specific authorized effect variant. Counting every candidate as equal may heavily favor patterns with many bindings, so choose a transparent selection policy. For the initial engine, recommend hierarchical optional choices:
1. Establish required scope and satisfy explicitly required features by compatible selection or report conflict.
2. For each selected unresolved output intent, build eligible pattern families after hard predicates, scope, allowed effects and constraints.
3. Choose family using profile weights (not proportional to family size). Then choose eligible pattern within family using declared variant weights. Then choose among eligible bindings under bounded policy. A multi-tag pattern belongs to one designated sampling family for this operation; tags aid queries and do not multiply probability mass.
4. If user requests uniform eligible pattern or binding sampling instead, use that stated policy. Neither method is uniform over final worlds.
5. Instantiate candidate and validate staged combined effects; if required dependencies fail, bounded alternatives/rebind. Optional branch may be explicitly skipped if unavailable or irrelevant. Log selected choice and reasons for excluded mandatory options.

Example arithmetic for one hypothetical selection only (not a simulation or calibrated setting): three eligible shape families have weights 4, 2, and 2. Their initial draw probabilities are 1/2, 1/4, 1/4. Suppose two eligible variants in the first family have equal internal weights; each initially has probability 1/4 of being chosen from this draw. The eventual worlds' probabilities differ because of binding, subsequent constraints, retries, and other choices. If all available choices are disabled (zero weights), return empty selection, never quietly switch to uniform. If a required choice cannot be satisfied under a weight policy, distinguish policy-disabled from semantic contradiction. A protected requirement cannot be overruled by preferred alternative, and avoid weighting cannot remove canon.

### 34.3 Composition mechanics
Inputs: user request, explicit intent/authority/scope, base revision, pinned library versions, applicable profile and seed if deterministic selection, ordered slot plan, budget. Outputs: draft proposal, view plan, accepted result if separately authorized, or typed reason for no/partial result. Manual authoring bypasses sampling; pure narration can bypass new assertions. New-world creation may select applicable versioned realm/premise, geography, time, inhabit and relation patterns by task. Optional content is selected on purpose or through declared profile, not because the world has a vacant field.

Algorithm specification (not code):
- Validate the request, including contradictory hard conditions. List required outputs, mark any already satisfied by accepted material, identify reservations and permitted optional scope.
- Read coherent snapshot. Form candidate roles from permitted existing references or bounded provisional creation. Use stable IDs and deterministic candidate ordering for reproducible choices; clarify when ordering changes across library revisions.
- Eligibility evaluation: required true guards, explicit negative guards, complete role bindings, authorization and scope. Mark unresolved prerequisites separately. Proposals outside allowed effects excluded. A requirement to preserve unknown origin must evaluate against reservations and proposed writes, not hidden invented answer.
- Weighted selection over eligible pools. Instantiate candidate in a staging structure, including exact effect dependencies. Record relevant version and trace, not necessarily every internal rejected candidate in the human view.
- Combined validation detects conflicting laws, overlapping states, protected facts, role/time mismatches, unauthorized disclosure, and new conflicts between otherwise valid patterns. Backtrack limited choices only under budget; do not abandon required premise. Declared no-op returns success only if optional, hold, or selected artifact satisfied.
- Revision boundary: no accepted write before explicit commit authority, except explicitly authorized bounded new creation through same validator. Retrying accept uses operation identity; stale base triggers revalidation.
- Return a readable artifact plus labeled proposal/accepted status, unresolved requirements, intentional reservations, relevant warnings. If completed, stop. Generation should not recursively create histories of every new incidental entity.

### 34.4 Deterministic replay and limits
Record actual accepted effect result, base revision, catalog definition versions, normalized request and policy, initial seed, PRNG algorithm/version, stable ordered eligibility/binding choices, trace and budget. Replaying a fixed deterministic request should give the same selected effects only where all dependencies are fixed and no nondeterministic operation is invoked. Separate streams by operation or stable decision slot so an unrelated local reroll does not accidentally consume global random draws and change other properties. More important than deterministic replay is preservation of actual accepted world and versioned history. A new catalog revision must not reroll accepted material. If future optional external assistance is added, its result is saved explicitly; no promise of seed replay.

Limit every operation by candidates considered, role creations, recursion depth, new records, retry effort and possibly wall-clock cancellation (if time cap changes outcome, trace exhausted state). Never claim a failed bounded search proves impossible: it may reflect catalog coverage, disabled choices, unavailable facts or exhausted effort. A true contradiction requires a defensible conflict among applicable required commitments. Unknown topology effects may be unchecked rather than inconsistent. No default numerical budgets are asserted without actual workload evidence.

### 34.5 Pattern interaction pitfalls
- Common-cause duplication: a later device recounts the same storm, not a second storm.
- Silent escalation: a large creature plus chance of combat does not create combat unless authorized. An optional threat can be skipped.
- Hidden requirement relaxation: no-god constraint cannot be "fixed" by selecting a secret true god to explain a magic effect. Preserve belief as claim; leave origin unknown.
- Genre bias: favoring unfamiliar combinations must not erase chosen convention or calm high fantasy. A profile is not a merit function.
- Coupled knobs: adjusting technology availability must not silently force one societal age, cultural practice or race-wide power.
- Forced connection: two unconnected realms need not have a route. No need to invent shared ancestry to unify independent cultures or make all plot threads converge.
- Explanation trap: a motif for ancient remains may generate a claim, not objective origins. Reservations apply to later region/history expansions.
- Branch leakage: one ending or civilization alternative cannot overwrite accepted canon without commit; an authoring branch is not a cosmological dimension.

### 34.6 First composer output preview concept
Return summary: "World: A landscape of ordinary river villages below an immense impossible sky. Two inhabited regions and one uninhabited dimension are established in this proposed draft. The maker of the largest structure is intentionally unknown. No actual gods are allowed. One optional local legend is recorded as belief. No story selected. No active apocalypse per request. Three requested constraints met; one selected property (cross-realm duration) remains undecided." Show protected lines with simple editing operations and open questions separately. Internal graph IDs, version pins and choices are inspectable when needed. This is hand-authored output shape, not produced by a real composer.


## Phase 35 — Starter procedural catalog (forty operations)

### 35.1 Catalog boundaries
The following 40 original pattern definitions are hand-authored specification-level candidates spanning eight families. Each table row is a compact contract sketch to be expanded into exact typed roles, predicates, finite budgets and effect templates when implementation is authorized. No numerical weight, completed machine-readable schema, supported implementation, test execution, or simulation is claimed. The Phase 26 collection of 63 narrative devices remains the larger creative taxonomy; these five narrative patterns demonstrate first vertical slice primitives, not a substitute for that taxonomy. Some operations are reusable world patterns; the control family represents operation-level primitives with no poetic content itself. Count neither as proof of number of different possible worlds nor quality.

All patterns share global requirements: compatible accepted premise, current scope/time, allowed effects, eligible bindings, protected facts and reservations preserved, stage proposals and validate. All optional outputs can be omitted. If an effect is necessary to the requested artifact and cannot be generated, report the proper failure. Never create new accepted records just to fulfill the roles of a pattern except when new provisional bindings are within authority. Bounds should be finite per instantiated operation; repeated use occurs only under task-level budget. Names are IDs for original definitions, not specific existing settings.

### 35.2 Topology and geography (T)
| ID / pattern | Bound input or permission | Proposed effects | Forbidden automatic inference |
|---|---|---|---|
| T01 Ordinary regional setting | Realm and region, conventional local material law selected or permitted | One locality, relevant land/water or qualitative climate; no required inhabitants | Every geography obeys Earth, all regions temperate, life exists |
| T02 Impossible interior | Exterior and interior role, extraordinary topology permitted | One exceptional interior relationship and optional directed access | Volume calculated from exterior, hidden maker, necessary portal mechanism |
| T03 Suspended lands | Realm and one/few places, extraordinary topology allowed | Aerial location(s) plus explicit local support/direction premise if desired | Buoyancy explanation, nearby society, mandatory danger |
| T04 Separate plane | One new/proposed realm and qualitative laws | Plane, scope and time-domain if requested; route optional | Access from every realm, divine ownership, forced universality |
| T05 Conditional passage | Two places/realms and access conditions, relationship allowed | Directed route with conditions/interval and optional known users | Bidirectional or universal access, explain creator, alignment of all clocks |

Use T01 for ordinary regions in extraordinary worlds. T02 needs no quantitative geometry. T05 can be a restricted passage distinct from observation or influence. A place can be observed but not visited. A route that opens seasonally may use local clock even if destination is timeless.

### 35.3 Beings, subsistence and environmental relation (B)
| ID / pattern | Bound input or permission | Proposed effects | Forbidden automatic inference |
|---|---|---|---|
| B01 Material inhabitants | Locality, selected embodied life, biological traits where applicable | Person/animal/community presence and limited selected needs | Universal human diet and social structure |
| B02 Nonmaterial being | Realm/ontology supports or permits conceptual/spiritual existence | Entity and selected capacities, needs applicability explicit or unknown | Food, reproduction, nation, material resource requirement |
| B03 Immense indifferent entity | Entity/location, extraordinary capacity and nonparticipation requested | Capacity/interest/disposition and optional observation; no action required | Weakness, counterforce, apocalypse or duty to explain motive |
| B04 Local subsistence | A community with applicable needs and locality with available support | One actual sustenance practice/resource relation and selected constraints; qualitative | Everyone farms, culture is determined by biology, full resource balance simulation |
| B05 Extraordinary environment | Locality, selected event or persistent law | Weather/landscape feature, actual influence or absence where established | Globally applicable climate, deity origin, necessary threat |

Separate event from possibility: B03 capacity can remain enormous across the entire setting without historic attack or foreshadowed future action. B04 uses material conditions only when relevant; a being that has an imposed alternative sustenance requirement should not be defaulted to ordinary agriculture. Weather may directly embody a selected mythic phenomenon, ordinary atmospheric process, or an opaque trait. Some landscapes can be simply beautiful.

### 35.4 Cultures, relationships, inequality and institutions (S)
| ID / pattern | Bound input or permission | Proposed effects | Forbidden automatic inference |
|---|---|---|---|
| S01 Local custom | Community and place; author permits cultural detail | One practice, participants and optional meaning/account, temporal qualifier | All members practice uniformly or entire species shares custom |
| S02 Reciprocal exchange | Two communities and available contact/access; exchange selected | Qualified relation, permitted goods/knowledge/services, optional meeting | Universal friendship, technological leveling or commerce in all domains |
| S03 Coexistence without central conflict | Communities and shared/permitted locality | Shared place, selected boundaries/cooperation/routines where requested | Need for rivalry, perfect harmony forever, mandatory assimilation |
| S04 Institutional inequality | Groups/institutions, scoped policy or historical relation expressly sought/permitted | Specific unequal rights/access/treatment mechanisms, affected communities, examples or claims | Innate moral worth or inferiority from species, individual uniformity, obligatory enslavement |
| S05 Tradition and negotiated relationship | Parties, selected tradition/institution, scoped interaction | Pact, rule, interpreted custom, change or persistence if requested | Automatic cultural fusion, identical magical skills, balanced combat |

Social relations can be negative, asymmetric, supportive, indeterminate or absent. A negative social relationship need not be universal across all people of a species. Technology and individual magic capacity are not one hierarchy. Relationships are mechanisms to express different treatment, historical distribution of opportunity, assimilation, slavery or liberation if selected, not a declaration that fantasy species embody fixed worth. If a creator chooses a mythic species with a biological ability, record precisely that ability and scope; no extrapolation to governance, morality or every individual. Animals as nonhuman characters or co-inhabitants can also have distinct cultural expressions as selected.

### 35.5 Magic and science/technology (M)
| ID / pattern | Bound input or permission | Proposed effects | Forbidden automatic inference |
|---|---|---|---|
| M01 Rare localized magic | Region/group and selected magical practice | Scarcity or access condition in particular place/time; optional observable effect | Mythic world implies common spellcasting, global impossibility |
| M02 Magic as craft or discipline | Technique and practitioners, access law selected | Learned skill, tools/materials if relevant, distribution or institution | Magic universal, all culture members adept, mandatory scientific explanation |
| M03 Advanced surviving artifact | Named object/structure and selected capacity | Existing device/function and uncertain or known maker if permitted | Civilization extinction, ability to replicate, forced power source |
| M04 Asymmetric technological ages | Two groups or periods and selected knowledge/system access | Local development level by relevant domains; channels/barriers for exchange | Single world-wide age; all tech advances uniformly; group inferiority |
| M05 Magic-technology convergence | Mechanisms/crafts and selected compatibility law | One bounded hybrid technique, or explicit distinction between mechanisms | Every supernatural phenomenon becomes engineering, loss of mystery |

A world can accept a technique's observable effect without knowing its mechanism. Magic access can depend on geography, institutions, apprenticeship, lineage traits, choice or law. A system that lets a community preserve an advanced object but lack means to manufacture new ones expresses distinct historical knowledge, material inputs and capability. Technological ages are local descriptive constructs whose meaning depends on the selected context; a world need not progress through an Earth-based linear ladder.

### 35.6 Divinity, religion and knowledge (D)
| ID / pattern | Bound input or permission | Proposed effects | Forbidden automatic inference |
|---|---|---|---|
| D01 Literal intervention | Actual allowed deity or permitted relevant entity; act/influence selected | Scoped effect on weather, landscape or society, event and relationship | Worship universally, continuous intervention, objective creator of whole cosmos |
| D02 Religion without actual deity | Scoped absence of actual gods established/required; permitted religious practice | Institution, ritual and attributed beliefs, no objective deity | Create secret deity to explain practice |
| D03 Divine hidden or withdrawn | Actual deity must be established or explicitly allowed; agency/disclosure chosen | Existence, distinct participation and knowledge restrictions | No mortal knowledge implies absence; concealed true answers for unrelated mysteries |
| D04 Disputed cosmology | Claimants/accounts, uncertain proposition, scope | Separate attributed claims and evidence; preserve existing truth or genuine unknown | Multiple mutually exclusive world truths; hidden canonical answer |
| D05 Sacred landscape | Place and belief/practice, possible actual influence only if separately specified | Sacred attribution, ritual geography; optional established actual causal statement | Sacred implies objectively divine, all inhabitants share faith |

D02 explicitly rests on no actual deity; a world whose god existence is not established can instead use D04 or D05 without passing the D02 hard negative test. D03 differs from author-undetermined divine existence. A real deity may influence only one region, ignore others, or affect physical geography without being worshiped. All of these can be expressed without giving a god automatically consistent mortal motivation.

### 35.7 History, ruins and catastrophe (H)
| ID / pattern | Bound input or permission | Proposed effects | Forbidden automatic inference |
|---|---|---|---|
| H01 Long continuity | Named place/community, historical span or relative era | Sparse anchors for sustained custom, stewardship or peace; no simulated yearly steps | Required wars, decline, progress or demographic calculation |
| H02 Open ancient structure | Structure/monument, permitted history context | Age/known appearance/use, optional explicit origin reserve if authorized | Hidden true builder, extinct empire, world-wide calamity |
| H03 Retrospective historical anchor | Existing endpoint/feature, relevant time and permission | Bounded plausible/mythic antecedent or attributed account; check chronology | Override existing causal history or protected reservation |
| H04 Catastrophe with phases | Selected scope, interval/state, event effects | Established disaster and future/active/ended status relative to compatible reference time; optional long-lived effects | Entire world affected, automatic recovery, forced survivors |
| H05 Successor or preservation | Named prior institutions/knowledge, event or period, permission | Surviving, adopted, lost or transformed practice in specified group/era | Everything regresses, all knowledge retained, obligatory civilization after extinction |

H04 can intentionally end a whole chosen realm and exclude survivors; no default happy ending or framework-required new society. H05 is ineligible for a protected no-survivor requirement within affected scope/time unless independently unaffected context is expressly allowed. H01 does not claim every unrecorded year was uneventful unless precisely established. H03 can produce history from a discovered structure rather than forward-simulating thousands of years. It can also leave events unknown. For history based on real-world influence, research provenance must distinguish documented inspiration from creator inference; fictional alternatives are original rather than replaying a protected work.

### 35.8 Narrative and discourse (N)
| ID / pattern | Bound input or permission | Proposed effects | Forbidden automatic inference |
|---|---|---|---|
| N01 Conventional local adventure | Chosen form, relevant roles/obstacle, permitted new events or select existing | Proposed bounded event sequence or narrative view and chosen endpoint | Force twist, cosmic consequences, sequel |
| N02 Observational journey | Place/viewpoint, route or allowed observations | Selected descriptions/ordinary moments, optional proposed new local scene | Mandatory antagonist, confrontation, ultimate discovery |
| N03 Mythic reveal | Known fact or separately permissible world proposal, view and disclosure access | Change narration order/disclosure; select encounter if authorized | Rewrite earlier accepted reality, disclose restricted fact |
| N04 Multiple testimony | Same event or question, attributed accounts and view | Present separate claims, retain single event ID and uncertainty | Duplicate event, force authoritative answer |
| N05 Quiet period or closure | Thread/scope, requested hold/end, optional activity if allowed | Pause, reflection, ordinary routine, ellipsis, closure or valid no-action | New threat because no plot progressed; conclude entire world |

The axis between genre continuity and genre shift is deliberate. A traditional knightly adventure is as valid as a contemplative cultural journal. A heavily dramatic tragedy can be chosen, without recovery. A detail can exist without payoff. The five rows are foundational operations; Phase 26's richer devices can map to combinations or additional patterns with declared scope.

### 35.9 Creator control primitives (C)
| ID / operation | Bound input or permission | Proposed effects | Forbidden automatic inference |
|---|---|---|---|
| C01 Lock scoped record | Existing fact/constraint and author permission | Stage explicit protect/lock; reference assertion/version | Lock every related entity |
| C02 Reserve question | Specified open question and reserve permission | Scoped unresolved answer policy, distinct disclosure if relevant | Invent secret answer |
| C03 Local reroll | Selected editable scope and allowed alternatives | New local alternative proposal, dependencies and retained facts | Rewrite unrelated regions/history |
| C04 Branch or imagine | Source revision, distinct alternative intent | New authoring branch or noncanonical proposal | Create in-fiction parallel universe by default |
| C05 Accept, decline or no-op | Coherent proposal and scope authority, or request to stop | Atomic acceptance through validator, discard or intentional unchanged state | Automatic partial writes, endless continuation |

These controls are explicit operations and not stochastic narrative family draws. They belong in the behavior vocabulary, not a random pool to be chosen without author intent.

### 35.10 Three complete hand-authored assembly briefs
These illustrate how the same catalog could be composed. They are not outputs from executed code, random samples, simulations, or claims that the proposed data contracts already work.

**Brief A — Villages of the Pale Canopy.**
Author request: wondrous but mostly quiet; high mythic geography, two culturally distinct living communities, common crafts but rare magic, no actual gods, ancient origin left unknown, no active catastrophe, short atlas. Proposed assembly: T01 ordinary river valley, T03 enormous canopy lands, B03 immense distant being, B04 local agriculture, S01 two customs and S03 coexistence, M01 localized practice, D02 a religion without actual deity, H02 origin reserve on vast canopy ruin, H01 continuity. N02 optional if a travel account is requested; not required for atlas.
Accepted-style brief illustration: Small farming settlements live beside a vast luminous hanging landscape, whose vertical reach remains qualitatively impossible. Winged craftspeople occasionally meet river traders, but no universal culture or moral classification follows. The sky being can move islands and is not currently involved in settlement affairs. The religion venerates remembered names; no actual deity exists in the chosen world. The origin of the luminous roof has never been settled by the author. No active catastrophe is present. The atlas can stop after recording several routes and selected traditions. No global war is required.
Protected facts: no actual gods, canopy origin unknown, peaceful current regional context. Not required: how canopy was constructed; stats for giant; detailed human population; narrative conflict. If civilization detail requested for valley, send compatible bounded request to existing tool, otherwise remain standalone.

**Brief B — The Chamber of Unremembered Rain.**
Author request: immense underground realm whose rules differ from surface; other inhabitants and advanced technology, dark discovery story; actual deities undecided, an ancient disaster occurred but some region was unaffected. Proposed assembly: T02 impossible interior, T05 seasonal one-way route, B02 nonmaterial entities, B05 extraordinary rain, S04 scoped unequal access to surviving knowledge if desired (not necessary for darkness), M03 relic capacity and M04 asymmetric access, D04 disputed cosmology, H04 historical local calamity and H05 preservation. N03 revelation restricted to known truths; N04 conflicting testimonies can preserve origin unknown.
Brief illustration: A small mountain's entrance opens onto immense land within a different geometry. Rain falls upward in a selected region, ordinary passage remains seasonal and one-way by accepted rule. Some communities operate surviving machines without fully understanding how to manufacture replacements; others trade in nonmaterial techniques. Several explanations of the previous disaster are attributed to different witnesses. The chosen time is long after the disaster for one affected region; another area was not destroyed. Actual deity existence not established. Discovery may present an impressive view of lost infrastructure without explaining all machines. It may end uncertainly or not contain a heroic conflict.
Protected facts: no forced ordinary embedding; passage restrictions; actual deity existence undecided; historical calamity scoped to affected region. No invented global extinction.

**Brief C — The Country at the End of the Bells.**
Author request: mythic tragedy during an actual terminal catastrophe of a specified material realm; no survivors in that realm after the endpoint, traditional local heroic effort but no mandatory victory; deity actively involved if selected by author. Proposed assembly: T01 (ordinary country) and optionally T04 unrelated plane only if author requests; B01 material community, M02 local learned practices, D01 actual scoped intervention, H04 established terminal event with current active interval. H05 recovery in destroyed scope after endpoint is ineligible. N01 chosen conventional attempt can be structured as tragic (completion and outcome policy selected) or N05 close with loss. A separate witness in another realm permitted only if requested and consistent, not a loophole for survivors.
Brief illustration: The country observes the final bells during a slow cosmic ending; an explicitly chosen deity's action changes the land. Several people continue their responsibilities and undertake a last effort, whose failure need not transform into victory. At the selected future end of the event, the material realm loses its living communities and no survivor group is established. The engine's accepted record can still house the prior interval, testimonies and narrative views. Final closure is valid. No restorative arc or extra realm is required.
Protected facts: actual ending, zero survivors within defined terminal scope, chosen current time during catastrophe. Not required: preserve any default settlement or force balance of divine power.

Across these examples, geography, deity existence, narrative tone, technology access and event relevance vary independently. The same foundation can support grand spectacle without a crisis, a technological/magical hybrid with historic collapse, and the actual end of society. None is an inherently more correct fantasy world.

### 35.11 One local variation walk-through (static input/effect expectation)
Use Brief A as an accepted hypothetical starting snapshot. Author locks the canopy origin reservation, no-god exclusion, route history and human village location. They ask to reroll the winged community's spring custom only. Scope is the custom; S01 has allowed new practice; an optional M02 may be eligible only if adding a learned technique is requested. Proposed result: a pattern of communal kite weaving or an interpreted seasonal greeting, with exact participants and period as permitted. Must not change species traits, establish a new deity, rewrite canopy maker, relocate village, or invent a world-ending threat. If selected customary practice implies previously forbidden divine existence as objective truth, reject effect or treat as attributed belief only if that fits author request; not a silent fix. A proposal can be accepted, declined or branched. This is a conceptual acceptance fixture and not a generator run.

### 35.12 Catalog maintenance
Every pattern needs original provenance (including research inspiration), definition version, explicit role/guard/effect descriptors, test fixture, and documented allowed uncertainty. A user-authored variant can alter weights, optionality and theme; changing semantics needs new version. Library could eventually be extensive without forcing all entries into every world. New definition and new world instance are separate operations. Catalog editing should permit reusable original patterns and imports with appropriate source permission, not reconstruct copyrighted settings, distinctive levels, characters, or assets. Pattern coverage should grow from observed gaps in actual user requests after prototype, not merely by adding thousands of synonymous motifs.

## Phase 36 — Storage architecture and implementation readiness

### 36.1 The database question is real, but separate from graph behavior
The user wants a full graph database of connections and themes. The world ontology, edge/role semantics and traversal experience are core requirements. The choice between a native graph backend and a transactional relational store with explicit graph representation determines query ergonomics, runtime deployment, migrations, persistence and tooling. It need not change authored facts or high-level generation logic if repository boundaries and export semantics are designed carefully; migration is work, not automatic.

Official documentation confirms SQLite targets application-local storage and supports recursive graph traversal in SQL [S1,S2], and documents atomic commit mechanisms under filesystem/hardware assumptions [S3]. Neo4j models labeled property graph data and offers declarative pattern and variable-length path matching [S4,S5]. These facts are not evidence of relative performance in the proposed engine. No storage benchmarks, implementation experiments or procurement were performed.

| Consideration | Embedded transactional repository + explicit graph records (SQLite candidate) | Native property graph database (Neo4j example) |
|---|---|---|
| Canon | Transactional assertions, roles, versions and edges with explicit schema | Nodes/relationships, transaction and revision schema still necessary |
| Traversal | Graph query facade over indexes and recursive queries | Native declarative relationship pattern/path queries |
| Local single-author use | Low deployment burden if local filesystem, short serialized writer transactions | Deployment/runtime management depends on product and environment |
| Rich n-ary assertion/event | Explicit relation/role records | Reified event/assertion nodes with role edges |
| Versioned snapshots and branches | Explicit revision/edge visibility in domain/repository queries | Explicit revision/edge visibility in graph queries |
| Flexible extension | Typed definition registry and controlled payload fields | Flexible labels/properties plus typed definitions handled by application |
| Strong graph perspective | Application can visualize and query actual typed edges | Graph-centric queries/tooling may suit deep graph work |
| Risk | Query complexity and traversal bottlenecks if poorly modeled; not native graph database | More infrastructure for some deployments, exact feature/version/license selection; native graph is not generation logic |
| Migration | Portable manifest, IDs and definitions required | Same; no promise of effortless backend interchange |

An ordinary Markdown export remains human-readable, but files alone should not be the sole persistent authority for transactional many-to-many canon revisions unless a robust alternative transaction design is selected. Avoid separate authoritative SQL plus native graph stores in early design: duplicated authority and cross-store commits are unnecessary complexity unless demonstrated need. Rebuildable indexes/projections are fine. A one-author local workflow is a recommendation, not confirmed target environment. Graph-native tooling could be the right choice if user specifically means native storage, if project workload needs it, or if their existing environment favors it.

### 36.2 Storage-agnostic graph API proposal
Core representation must expose typed node/record IDs and role-bearing relations, filter by branch/revision, domain/scope, time and optional knowledge policy. Queries:
- Neighbors(subject ID, relationship kinds, direction, within-scope/time/revision): bounded adjacency.
- Related(start ID(s), predicate path patterns, max hops/visited count, optional time/scope): bounded paths with cycle prevention and exact support refs.
- Facts(subject, predicate, scope, time, snapshot): returns scoped positive/negative/unknown/inapplicable/conflict and provenance, rather than null implying false.
- ClaimsAbout(proposition or subject, claimant, view policy): attributed content, cannot promote to objective fact.
- ExplainAssertion(assertion): explicit support/evidence graph only; no thematic correlation mislabeled as causal support.
- Dependents(changed facts/policies, base snapshot): material dependencies, including scope/absence queries, not every reachable node.
- VisibleProjection(view, snapshot): authorized selected facts/claims and disclosure limits.
- Stage, validate, commit, reopen, branch, export per technical v0.1.

Graph walks must obey hop/result/effort bounds with visited keys that handle branch/revision and scope. A truncated path search is not proof no connection exists. Relation types carry direction and semantics. A route can be one-way, a relation may be qualified by interval, knowledge propagation requires declared rules, and thematic similarity is not a historical link. Query graph across evidence/library and canon only by explicit, provenance-bearing cross references; never inherit a media stereotype as canon. Store semantic graph independently of visualization; no mandatory graph editor for authors.

### 36.3 Proposed persistence contract in one repository
Records: project, branch, immutable revision metadata, entities and versioned assertions, explicit relationship/role records, definitions with immutable versions, laws and exceptions, scope/time, events and claims, constraints/reservations, proposals/changes, support/dependency records, views/artifacts, provenance. A first implementation could store immutable versioned records and current-head projection per branch in one transactional repository. A write boundary atomically advances branch head and persists coherent accepted effects once. Versioned library references ensure later catalog edits don't reinterpret accepted data. Multi-actor collaboration or remote writers may require different storage and consistency policy; not a target to assume.

Portable export should include project manifest, canonical IDs and assertion versions, edge/role qualifiers, scope/time and constraints, claims and knowledge, reservations, referenced definition snapshots or immutable references, event/proposal/view lineage as appropriate, and readable narrative/brief projections. Import is validation plus explicit project mapping, not label-based merging. Store final procedural results so saved worlds survive changes in randomizer/catalog. Stable IDs and branch references are application-owned rather than persistence provider internal node IDs, to make export and possible later backend migration practical. Choose exact wire format and physical schema during a bounded implementation design once backend confirmed.

### 36.4 Decision register and next gate
Approved by user:
- Independent fantasy world composer with optional storytelling and controlled randomization; possible compatible human civilization generator elaboration later.
- Procedural generation as best core approach. It must be able to produce useful complete world artifacts without calling an AI model. AI not required or being built now; optional assistance can be considered separately.
- Continuing technical design and no simulation at present.

Recommended technical choices (not yet approved):
- Versioned data-driven definitions, finite pattern evaluator with typed guards/effects, expandable predicate registry.
- Bounded family/variant sampling, deterministic seed trace where fixed, preservation of chosen accepted results.
- One canonical transaction boundary; four semantic graph namespaces and immutable world revision history.
- Modular core with optional UI/presentation adapters and later external elaborator interface.
- If local single-author deployment desired, embedded transactional store with explicit graph data and graph-query repository (SQLite as candidate). If explicit native graph backend required, evaluate a suitable native one instead.
- First vertical slice: original small starter catalog, manual/guided/random draft, explicit accept/reopen, protected local reroll, read-only brief/optional scene, no required model or civ generator. Begin with representative subset of 40 operations, not every device or research motif.

Still unresolved: native graph storage requirement vs storage-agnostic graph model, development environment/repository, programming language/runtime, library file format and schema, intended app form, workload/performance targets, actual external tool interface, initial catalog expansion beyond examples. No code, simulation, benchmarking or database setup was carried out. No existing generator or unrelated software project was inspected or altered.

One next decision: whether typed graph records, traversal/query API and inspectable graph relations in an embedded transactional database satisfy the intended graph requirement, or whether a native dedicated graph DB is required from day one. Recommend the former as a starting option IF local single-author deployment is appropriate; do not conflate graph-as-model with non-graph functionality. The user expressed full graph connection/database intent; native storage could be an intentional requirement and should not be silently waived. Ask this decision before locking stack. The next design can then specify physical schema, package/repo and executable pattern format after intended environment is clarified. Do not start implementation until user approves.

### 36.5 Reference basis and limitations
[S1] SQLite, Appropriate Uses For SQLite, https://sqlite.org/whentouse.html.
[S2] SQLite, The WITH Clause, https://sqlite.org/lang_with.html (graph traversal examples).
[S3] SQLite, Atomic Commit In SQLite, https://sqlite.org/atomiccommit.html.
[S4] Neo4j, What is a graph database, https://neo4j.com/docs/getting-started/graph-database/.
[S5] Neo4j, Patterns and Variable-length paths, https://neo4j.com/docs/cypher-manual/current/patterns/ and https://neo4j.com/docs/cypher-manual/current/patterns/variable-length-paths/.
Project basis: technical design v0.1, cumulative Phase 32 master, Phases 26–31 design and research. The patterns and briefs are original contract sketches; tags, naming, typed semantics, serialization and default weights await implementation decisions. All expected behaviors are untested. This is a proposal for the engineering specification, not an existing procedural product.
