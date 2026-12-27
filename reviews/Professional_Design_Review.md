# Fantasy Narrative Engine — Professional Design Review
27 December 2026 | Read-only review | Findings for author decision

## Executive verdict

**Endorse the independent fantasy narrative engine direction; defer full implementation until its composition contracts and narrative devices are specified.** After 25 research phases, the main risk is no longer insufficient breadth of fantasy research. It is building an excessively elaborate system that can represent everything but cannot generate, edit, or intentionally leave alone a good narrative.

The author's latest clarification is central: conventional generation, historically grounded detail and familiar tropes are not inherently undesirable. They may be valuable narrative devices. Similarly, a narrative should be allowed to breathe. The engine must not compulsively introduce crises, explanations, novelty, causal links or climactic payoffs. It must also not prohibit them. A straightforward knight-and-dragon romance is as legitimate as an uninhabited impossible cosmology.

This is a review by one AI through three professional lenses, not three independent human experts. It assesses research and proposed architecture, not production code or the user's existing human city/civilization generator, whose implementation and interfaces remain unexamined. No simulations, implementation, migrations or edits to the source research were undertaken.

### Document integrity and review basis

All three latest Library documents were materialized read-only, version 1. The master ends byte-for-byte with the full phases 17–25 installment; the separated specification ends with the exact Phase 25 section and its reference register. Counts below are whitespace-separated words.

| Document | Library ID | Words | Bytes |
|---|---|---:|---:|
| Holistic_Fantasy_Worldbuilding_Master_Research_Phase_25.md | libfile_25d91b42d7e8819185995bb425cc639f | 92809 | 691879 |
| Phases_17_25_Fantasy_Narrative_Engine.md | libfile_f0943690f5848191aa8dfca8b43f3f0d | 15200 | 106022 |
| Fantasy_Narrative_Engine_Candidate_Specification.md | libfile_06261733c7b48191817eebdb3f4d83f1 | 4323 | 31824 |

The latest installment includes 40 composition-axis rows, 22 profile rows, 24 initial pattern rows and 32 proposed requirement IDs. These are meaningful research inventories, not implemented functionality. Sections cited below refer to the numbered phases; NAR IDs refer to the candidate specification. The earlier three-lens review remains historical evidence about the original prototype and graph, not a new audit of either.

| Review area | Assessment |
|---|---|
| Creative vision and independence | Strong |
| Theoretical foundation and mythic freedom | Strong, provisional |
| Narrative craft and discourse operations | Underdeveloped |
| Executable generation and validation contracts | Incomplete |
| Authoring and randomization workflow | Promising, underspecified |
| Implementation readiness | Not yet ready for full development |

Severity labels concern design risks before implementation; they are not findings of defects in software that has not been written.

## A. Creative and literary design

### A1 — High: the world grammar needs a narrative grammar

Evidence: §17.1 separates world composition, mythic history, narrative opportunity, story composition and civilizational elaboration. §20.3–20.4 provides patterns for entities and events. §25.3 includes a narrative view record; NAR-24, -25 and -32 call for presentation integrity, optional plot and multiple experiences. These are good foundations. But §25.6 is essentially a setting summary with possible experiences. There is no comparably defined contract for a scene, narrative sequence, local thread, reveal, shift of focus, promise or ending.

**Recommendation:** make optional narrative composition a distinct responsibility. World generation can produce a complete atlas without any story. An author can also develop a story with much of its wider world undefined. The engine should support individual scenes, short chronicles, travel episodes, quiet observations, incomplete myths and fully formed arcs without requiring them all. A device that rearranges or withholds established information is different from an operation that creates a new world event. A narrator should not acquire authority to rewrite world facts merely because a story would be more dramatic that way.

### A2 — High: do not mistake freedom from convention for freedom from all constraint

Evidence: Phases 16–25 rightly resist compulsory naturalization, crisis and plot. Some anti-cliché language and examples could be interpreted too aggressively in implementation. A user might want a conventional medieval kingdom, heroic monster-slaying, a literal malevolent entity, a cosmic war, a tragic apocalypse, a world governed by a single set of supernatural laws, or an ordinary local romance. Those are valid choices, not inferior results. A particular selected constraint or story form may be a firm creative requirement.

Three different uses of conventional generation deserve explicit support:

- Stable genre: a familiar knightly tale remains familiar; no twist required.
- Layered genre: a grounded human town in a fantastical cosmology supports a mundane local narrative.
- Genre recontextualization: establish a familiar baseline, then gradually reveal a larger truth or shift perspective. The apparent genre changes because the audience's understanding expands; the world itself may not change.

Gurney's account of Dinotopia describes the map-led design and deliberately chosen constraints on kinds of creatures alongside the premise of intelligent dinosaurs [R2]. The lesson is not that every fantasy should be realistic. Chosen restrictions can make an unusual premise stronger. No genre constraint should be added or broken merely to make the result statistically novel. Conversely, the engine should not discard believable history because a high-fantasy profile was selected.

### A3 — High: narrative restraint is a positive capability

Evidence: §17.4 has bounded expansion, §20.4 includes quiet persistence and unvisited horizons, and §23.5 warns against overconnection. Good. But an expansion budget is not an artistic theory of restraint. A scene can be complete while many possible details remain unexplored. A quiet interval may allow reflection, attachment, travel or recovery; it need not contain an event designed to advance the plot. A long historical period need not have an inventory of every occurrence.

Proposed principle: **A narrative may remain quiet, incomplete, independent or finished. The engine must not regard unoccupied space, unexplained phenomena, disconnected threads or a lack of escalation as defects requiring further generation.**

Distinguish a gap available for future authoring, an intentionally omitted interval, an explicitly reserved mystery, a quiet interval with no relevant event, an unelaborated region and a concluded thread. These are different authoring or discourse states. A skipped century does not imply that nobody lived during it. A closed novel does not imply that the world ends. An unusual object may exist without becoming a puzzle. A storyteller may decide not to generate a continuation. Do not force a recurring detail into foreshadowing just because it could become a plot device.

Narrative time is distinct from elapsed fictional time. The scholarly distinctions among order, duration and frequency, and among information available at different focalizations, provide a vocabulary for this [R5–R6]. A story may devote a chapter to a farewell and a sentence to a century. No fixed rhythm, conflict density or universal act structure should be imposed.

### A4 — High: add a narrative-device library

A device is a reusable artistic operation, not simply a motif or an obligatory event. The composer can select it when useful and may choose not to use any. The following candidate library is deliberately varied rather than exhaustive.

| Device | Function | Example | Boundary |
|---|---|---|---|
| Establish convention | Create familiar expectations | A knight travels by customary roads | Familiarity need not be subverted |
| Contrast / juxtaposition | Place dissimilar scales or tones together | A market beneath an impossible sky | Proximity need not imply a causal link |
| Foreshadowing | Introduce a cue later given significance | A chart has an unexplained blank margin | Not every detail is a promise |
| Gradual revelation | Reveal information at selected moments | Beyond a familiar coast lies a realm unlike any known geography | Preserve prior observations |
| Recontextualization | Change the apparent meaning of existing information | The village bell is recognized as part of a larger tradition | No silent revision of established facts |
| Dramatic irony | Audience knows something a character does not | Reader understands a gate that the traveler misinterprets | Keep viewpoint permissions separate |
| Focalization | Filter through a particular perspective | Two residents experience a divine sound differently | Perspective does not determine objective truth |
| Unreliable narration | Present incomplete, mistaken or deceptive accounts | A chronicle attributes a monument to the wrong founder | A statement can exist in canon without its content being true |
| Frame / nested narrative | Embed other stories in a narrative | A shrine keeper tells a creation story | Embedded fiction is not automatically objective world fact |
| Environmental storytelling | Communicate history and meaning through surroundings | Reused stone, abandoned gardens, preserved repairs | Interpretations may remain incomplete |
| Motif / thematic echo | Create symbolic resonance | Lanterns recur in unrelated festivals | Symbolic links need not imply common origin |
| Symbolic transformation | Make an idea or experience literal where chosen | A promise becomes a traversable place | Requires a fictional premise if it alters reality |
| Expansion of scale | Disclose a larger world | An ordinary valley proves to be a threshold | No compulsory escalation afterward |
| Contraction of scale | Return attention to intimate concerns | A cosmic traveler returns to a friend's home | Care and ordinary life matter in themselves |
| Scene / pause / summary / ellipsis | Control narrative attention rather than fictional occurrence | Linger on a meal, skip decades | No quota for significant events |
| Digression / texture | Allow atmosphere, culture or character | Craft lesson, quiet walk, conversation | No mandatory later payoff |
| Parallel threads | Support independent narratives | A temple ritual and distant voyage | No forced convergence |
| Recognition / reversal | Shift interpretation or expected outcomes | Travelers realize they share an old connection | Respect known identities and chronology |
| Eucatastrophe | Allow an unexpected favorable turn | A feared permanent separation ends in reunion | Not a compulsory happy ending or arbitrary rescue |
| Tragic reversal | Allow irreversible loss and meaningful failure | Restoration cannot save an important place | No requirement that all serious stories be tragic |
| Mythic intervention | Permit divine, symbolic or inexplicable action | A deity grants passage | Honor selected premises; not every wonder requires engineering |
| Ambiguity / gap | Retain multiple interpretations | A tower's ultimate origin remains open | Do not secretly invent a solution |
| Closure / open ending | Conclude the requested thread, not the whole world | Traveler returns home; the far realm remains unexplored | No compulsory sequel |
| No intervention | Respect the existing passage | A peaceful summer remains peaceful | Valid creative action, not generation failure |

Sources: Niederhoff on focalization [R5]; narratological concepts of time [R6]; Jenkins on narrative space, embedded and emergent narratives [R7]; Flieger's scholarly account of Tolkien's eucatastrophe [R8]; Le Guin's alternative to compulsory heroic narratives [R9]. These support general artistic distinctions, not the proposed implementation.

A device record should declare artistic purpose, eligibility, the narrative layer affected, permitted new facts, audience or character knowledge, optional relations, completion condition, failure modes and whether no operation is permissible. Some devices are purely presentational; others propose events or premise changes. The engine should not use a device simply because it has been listed.

### A5 — High: the examples need more contrast

The Phase 23 examples are useful qualitative counterexamples to restrictive genres. The latest worked cases repeatedly use gentle gardens, songs, archives, indifferent beings and unanswered origins. That is an observable tendency of the authored examples, not a demonstrated bias of an implemented randomizer. Add conventional heroic quest, deliberate tragedy, gothic horror, fierce cosmic conflict, interpersonal romance, comic misunderstanding, small-scale knighthood and complete extinction examples alongside peaceful and ambiguous worlds. Validate the range in both directions. A peaceful setting need not be hiding a disaster; an apocalyptic setting need not be softened to preserve default cities.

### A6 — One world, six different narratives: original hand-authored fixture

Shared canon: an inhabited ring-shaped country of ordinary farms and fortified towns surrounds a distant outer rim. An immense sleeping being exists beyond it. Its relation to the origin of the country is not established. Long-standing roads and annual celebrations exist. One traveler has recorded distant lights. No cosmic crisis, villain or prophecy is specified.

| Narrative | Choice of experiences | What stays independent |
|---|---|---|
| Knightly romance | Local obligation, travel, selected adversary, return | The enormous being is merely a landmark; a simple adventure is valid |
| Mythic revelation | Familiar roads, puzzling map, crossing the outer rim, changed understanding | Origin remains open; no requirement for a threat |
| Pastoral | Festival preparation, a visitor and an apprentice's craft | No obligation to connect the guest to the cosmic being |
| Tragedy | A person's local obligations culminate in an irreversible loss | The entire world need not suffer, and a god need not cause the loss |
| Archaeological account | Later investigator compares route marker, chronicles and conflicting legends | The investigator need not discover the ultimate truth |
| No story | Map and setting description alone | No protagonist and no compulsory next event |

New actions or facts may be proposed when the user chooses a story; a different ordering of established information is not a new world event. This fixture is a proposed acceptance demonstration, not a generated result. A detailed town can be requested from the existing civilization engine but is not necessary for any of the views.

**Creative verdict:** preserve the world model, explicitly support narrative devices and deliberate genre constraints, and give silence and nonintervention first-class status.

## B. Procedural systems architecture

### B1 — Critical before broad development: vocabulary is not an executable grammar

Evidence: §18.2–18.3 and §20.4 describe axes, profiles and patterns. §20.3 labels its sample YAML as illustrative rather than executable. §24.3 describes a workflow in prose. The spec has correct concepts but does not establish how bindings are found, how a pattern changes state, or how unsatisfied prerequisites and conflicting candidates are handled.

A graph is not itself a generator. A research edge is not a canon assertion; a canon assertion is not an executable rule; a pattern name is not a generative operation. Define a small pattern contract with typed roles, scope, eligibility, conditions, proposed effects, optional outputs, failure outcome, budget, provenance and dependencies. A legitimate no-op is acceptable for optional content; an unsatisfiable hard request requires a report. Budget exhaustion is not proof that a requested world combination is impossible.

Grinblat and Bucklew's 2017 Caves of Qud paper [R1] is a particularly relevant primary reference: it describes state transitions and replacement grammar with retrospective rationalization of significant biographical events. It supports generation without a complete historical simulation, but does not establish an approach for arbitrary multiverse canon, user revision or general story construction. Preserve the distinction rather than overgeneralizing a successful technique from a specific game.

### B2 — Critical: specify canon, uncertainty and absence precisely

Evidence: §23.1–23.3; §25.3; NAR-09, -17 through -20. Correct principles, incomplete conflict semantics. A minimum fact contract needs stable identity, predicate, value, applicability, scope and relevant time; for some properties cardinality matters. Define distinct dimensions instead of one status flag.

| Dimension | Examples |
|---|---|
| Authoring status | proposed, accepted, rejected, superseded |
| Truth commitment | established positive or negative assertion, unresolved |
| Applicability | applicable, inapplicable, undecided |
| Knowledge | known to observer, unknown, disputed, inaccessible |
| Disclosure | permitted in this view, withheld, previously revealed |
| Authoring constraint | editable, locked, prohibited, reserved open |
| Provenance | author, accepted generation, imported proposal, derived rule |

A canon fact can establish that someone made a false claim. The author's permanent mystery can be locked while a character believes an answer. A conceptual being's diet may be inapplicable, not zero. A missing field does not prove that a property is absent. A global exclusion of gods must constrain future proposals, not simply mean no god is currently in the graph. A view with no divine intervention is different from a world without divinity. A zero randomization weight and an ontological prohibition are similarly distinct.

For an analogy, SHACL defines validation of a data graph against a separate shapes graph with a validation report [R10]. That is a relevant precedent, not a recommendation to choose RDF or SHACL. Decide the semantic contract first, then choose a fit-for-purpose implementation.

### B3 — High: define law scope, conflict detection and optional exception

Evidence: Phase 21 and §23.2 describe heterogeneous reality and priority; NAR-13–15 and -19–20 require scope-aware behavior. The minimum next design must distinguish inherited default from non-overridable law, explicitly scoped override from conflicting assertion, and author-approved paradox from accidental contradiction. Do not add a secret god in a world where the author excluded all gods. Do not reject a larger-than-exterior cavern merely because Earth geometry would forbid it. Do not invent a new realm or time window simply to evade a locked fact.

Suggested validation outcomes: valid, valid under declared exception, underdetermined, inconsistent, inapplicable, and unchecked. Unknown is not false. Unchecked is not proof of conformance. Deliberately contradictory mythic premises may be representable, but their effects must not make every unrelated assertion valid. The first version can support qualitative exceptional facts without solving unrestricted paradox logic.

### B4 — High: give time and event updates consistent semantics

Evidence: §21.4 and §22.2–22.5; NAR-15–16. The old historical prototype misclassified a future catastrophe, a previously reported defect. No new verification or repair of the prototype was performed. It is not a defect of the unimplemented narrative engine.

Distinguish occurrence, effective interval, local calendar, identity persistence, selected present and order of disclosure. In a linear comparable domain, define beforehand how event start and end boundaries are treated; a timeless or unaligned realm may have no comparable status. Define how a sequence of events changes the same property and how retrospective insertion affects established present facts. A future event is not a current condition, and a later narrative reveal is not necessarily a historical change. A reality-altering event may revise an ontology, but it should be an accepted event with explicit scope, not silent correction.

### B5 — Critical before persistence: revision and presentation boundaries

Evidence: §20.5 and §24.5 correctly propose staging, stable identity and different dependency types; NAR-22–24 and -30. Need exact behaviors when rules, author edits and narrator proposals compete. A proposed change references a base revision; if the world changes before commitment, revalidate against the current revision or report conflict. Accepted changes should be atomic; discarded proposals must not modify accepted canon. A branch preserves the original. Derived facts need support records; when support changes, identify what needs revalidation rather than deleting everything reachable on the graph. Rename does not change identity.

Distinguish three operations: select and describe accepted facts, propose new facts, and compose expressly noncanonical possibilities. An author can accept a bounded multi-fact proposal without approving every adjective. No presentation system acquires hidden authority to write canon. The narrative can make new proposals when invited; it can also remain entirely read-only. Separate author-undetermined mysteries from hidden answers so that neither text generation nor an external tool fills them silently.

### B6 — High: the randomizer must preserve control and creative variety

Evidence: §24.4 recognizes weighting and expansion bias, NAR-06 requires future distribution evidence. A large number of theoretical combinations is not evidence of useful variety. Uniform pattern sampling may favor categories with many variants. Preference weights can interact with eligibility and expansion budgets. Overcorrecting toward anti-cliché results can be another unwanted constraint. Full randomization should support conventional and unusual worlds, and absence cases, not privilege a narrow aesthetic.

Keep sampling weight, requirement, prohibition and mystery permission distinct. An option weighted zero is not selected by that operation; it need not be impossible in existing canon. When no eligible alternative remains, report that state instead of silently relaxing a hard lock. A bounded partial result with clearly listed unresolved requests can be useful. Persist accepted result, library version, configuration and generation trace; a seed alone may not reproduce every external or evolving algorithm.

Smith and Whitehead's expressive-range analysis [R11] provides a useful evaluation precedent: measure meaningful output variation and parameter effects, not simply the number of results. Future tests should examine combinations, selected exclusions, lock integrity, bias, structural repetition and useful convention as well as originality. No such tests were performed.

### B7 — Moderate: do not turn conceptual components into excessive deployment architecture

Evidence: §25.2 explicitly describes seven logical responsibilities, not separate services. Preserve that decision boundary. Add a narrative-device and composition responsibility, not necessarily another service or database. A graph model does not determine storage technology. No particular LLM, programming language, framework, runtime or data store is required by the research. If assisted generation is later used, its output should be proposals subject to the same authoring authority. The existing civilization engine remains an optional, bounded elaborator, not an assumed code dependency.

**Systems verdict:** validate a small, inspectable semantic composition contract before undertaking full implementation. Do not resume civilization simulations.


## C. Product and authoring design review

### C1 — High: define the artifact, not just the scope of the engine

Evidence: §17.1 and §25.1 describe a world brief, mythology, maps, stories and game-facing data. NAR-01 says produce and reopen a complete world, while NAR-02 says a valid world brief. Completeness currently depends on interpretation. A catalogue of 40 axes need not all be populated to produce a useful artifact. An author might want a single unnamed temple or an entire cosmology. Require the user to be able to finish at their chosen scope.

Recommended first product milestone: a persistent, structured world brief that can be read and edited as a human-friendly document, with persistent entity and event references, visible constraints, open questions and optional narrative excerpts. It need not commit to a GUI layout, a specific format or a separate product from other tools. Its purpose is to provide a thin vertical slice of the full workflow, not to restrict the long-term vision. Later maps, atlases, mythic chronologies, story planning, game exports and external elaboration can build on it.

A minimum world brief may contain only what the user requested: a premise (or explicitly unbounded composition request), relevant entities and relationships, selected history or intentional absence, accepted state, and any unresolved conditions. A plot or even civilization is optional. Define successful completion as fulfilling the requested scope and hard constraints, with deliberate unknowns disclosed and unmet requests labeled, not filling every record. A narrative brief may have viewpoint, scope, intended experience and selected events; an open ending can be complete.

### C2 — High: authoring controls should reduce work rather than create a database administration task

The user wants every combination, a randomizer, intentional constraints and room for a narrative to breathe. Forty settings are useful inside the ontology, but exposing all settings at once would be an unwieldy first experience. Nine modes are currently described in §24.1. Some are different intentions for the same underlying operation, rather than nine separate application screens. Preserve full capability through progressive disclosure.

Recommended simple interaction:

1. Start from a brief, preset/profile, premise, selected entity, or a completely random request.
2. Offer a few high-impact controls: mythic extent, environment/topology, magic and divine availability, inhabited/uninhabited, story focus, tone, desired historical depth, and amount of creative autonomy. Only show applicable context.
3. Generate a coherent, editable proposal. The world may be drafted automatically within allowed bounds, not constantly interrupted by permission questions. Clearly distinguish what is accepted from what is still proposed.
4. Let the author lock selected facts, express preferences, exclude a premise, reserve a mystery, or leave a field open. Make these operations understandable without technical terms.
5. Support local expansion, alternative directions, rollback and branching without forcing regeneration of unrelated regions or closing a story's open space.
6. Allow the author to stop, export and return later. No persistent creative project should require ongoing generation.

The system can be a co-creator, curator or restrained editor, depending on the requested operation. Mixed-initiative PCG scholarship explicitly addresses tradeoffs in human/computer co-creation [R12]. It does not dictate our interaction design. The product's success condition is ordinary creative use, not asking users to manage an ontology or inspect graph transactions unless they choose to.

### C3 — High: author control includes permission to let the narrative generate

Do not translate acceptance/preview into a requirement for a human decision before each generated fact. The world must permit broad delegated creative decisions for a full-random or guided generation. If the author requests an established medieval genre or deliberately wants convention to be broken, use it. The system may invent details within the authorized scope and then show a coherent result. A hard conflict, irreversible revision of accepted material, or a change outside the scope requires a separate choice. The author can accept a whole world proposal, a single event, a local expansion or simply a piece of prose.

Likewise, do not translate narrative restraint into mandatory inactivity. Sometimes a new event is the correct creative move. A quiet middle can be followed by a confrontation; deliberate escalation, resolution and revelation can be essential to a chosen story form. Restraint is a decision to honor the current narrative's purposes. The product should offer modes or controls for continue, elaborate, alternate, hold, or conclude, without enforcing a beat schedule or a universal completion template.

### C4 — High: optional stories should not overwrite the world, and a world should not dictate all stories

One authoring job may focus on a character and land that is still being invented. Another may use an accepted world as the setting for several alternative plots. Distinguish accepted events, narrative proposals that would modify the timeline, alternate noncanonical arcs, and views of the same accepted events. Where an author elects to make a narrative canon, commit intended facts rather than all incidental text. If a purported narration contradicts established knowledge, decide whether it is a character's claim, a noncanonical story, an intentional revision, or a mistaken output. Do not collapse these into one 'truth' field.

A suggested lightweight distinction for the future system:

| Story operation | Authority granted |
|---|---|
| Tell | Select and arrange existing facts or claims within disclosure rules |
| Imagine | Propose alternatives without committing canon |
| Continue | Propose new scenes/events under the chosen scope and selected story constraints |
| Accept | Commit selected proposals or an entire authorized bounded draft |
| Rest | Preserve existing world and narrative; no demand for further content |

These are proposed capabilities, not five mandatory buttons. In a fully random world request the operation may include composing and committing a bounded world if the user has chosen that behavior.

### C5 — Moderate: integration should follow the first usable standalone workflow

Evidence: §25.5 and NAR-01/26 correctly make the realistic generator optional. That is a sound architecture decision in the research, not a finding about the existing tool. Do not recreate its capabilities or assume the narrative engine should share its datastore or accept its internal model. Start with a self-contained world and story. If the user later requests realistic detail for a compatible human locale, use a scoped request carrying established premises and accepted boundaries. The external system may have no suitable interface today. If so, defer integration without blocking the narrative experience. Do not ask a city generator to prove that a mythical feature is physically constructible.

**Product verdict:** offer a small set of comprehensible creative workflows with optional advanced controls. Protect the user's right to direct, delegate, constrain, randomize, revise, rest and end a narrative.

## 3. Research provenance and maintenance

### R1 — High: preserve the cumulative master but distinguish current guidance from historical exploration

The first heading of the latest master still reads “Master research edition — Phases 1–7” (line 3); the front executive synthesis and critical-review addendum describe that earlier stage, not the latest independent narrative engine. The document later appends the correct updated direction in Phases 16–25. This is an understandable consequence of preserving prior text verbatim, not proof of content loss. But a developer starting at page one could apply an obsolete objective and build another civilization simulator.

Recommendation: create a short current-direction cover/index or companion decision register, with superseded research directions distinguished from still-valid theory. No historical material needs deletion. Mark source books, case comparisons, research hypotheses, accepted user directions, candidate requirements and future decisions separately. The master is a reference library; it should not be treated wholesale as an implementation brief. The candidate specification is the right location for current proposed requirements, once reconciled with this review.

### R2 — Moderate: citation and content coverage

A targeted check found the Caves of Qud developer's 2017 paper, which is more direct evidence than the earlier GDC summary. The GDC summary's thesis checks out. Gurney's account appears in a retrieved excerpt; direct page opening was unavailable, so the creator's returned excerpt is the basis used. Mixed-initiative content creation and expressive-range analysis are useful methodological references. No attempt was made to verify all 25 phases' bibliographies or every lore claim. The earlier historical graph's numbers and the earlier prototype findings are not treated as properties of the new narrative engine. Any old source-to-rule relation imported later should be reviewed for relevance, provenance and licensing.

The theory is strongest when it abstracts methods from works rather than harvesting franchise lore as content. Broad Western fantasy focus is appropriate to the user's intent, but the term universal remains an ambition. It does not establish completeness across literary traditions, mythologies, present cultural contexts, game forms or narrative styles. Future library expansion should prioritize actual gaps in supported motifs and devices rather than claiming to enumerate every story.

### R3 — Crosswalk against first critical review

| Earlier review concern | Current state | Disposition |
|---|---|---|
| Culture and identity not sufficiently represented | Phases 8–10 deepen transmission, power, identity; later phases preserve nonessentialism | Strong conceptual progress, not implemented |
| Descriptive graph mistaken for causal model | Phases 17–20 separate research catalog, world graph and grammar | Addressed conceptually; operational contract still open |
| Realism versus mythic freedom | Phase 16 and later realm/law theory establish extraordinary premises | Directionally resolved; chosen realism remains useful |
| Compulsory conflict and apocalypse | Explicit absence, flourishing and nonplot cases | Good; avoid inverse bias against dramatic stories |
| Temporal classification defect | Phase 22 records scoped past/current/future distinctions | Old defect remains open; new spec needs temporal semantics |
| User control and cross-scale continuity | Stable IDs, locks, branching, optional elaboration | Valuable direction; exact revision and scope behavior unfinished |
| Creative usefulness | Profile combinations, handcrafted world examples, evaluation plans | Further narrative-device and qualitative acceptance cases required |
| Broad validation | Original toy simulations remain evidence about internal assumptions only | Simulation paused as requested; no new tests or implementation |
| Existing graph and prototype | Earlier artifacts retained | Do not assume they constitute the current narrative engine |

## 4. Consolidated design recommendation

### 4.1 Keep seven existing responsibilities; clarify the story boundary

The seven responsibilities in §25.2 are still sound. The architecture does not need to become eight services. An explicit narrative grammar and narrative-view state can belong to the composition library/composer and presentation responsibilities. The conceptual flow is:

- Research evidence inspires versioned motifs, devices, types and patterns.
- Author constraints and requests direct a composer.
- World grammar proposes entities, relations, histories and laws.
- Accepted changes become persistent canon through a validation/revision boundary.
- Story grammar chooses perspective, rhythm, genre expectations, reveal order, optional scenes and proposed world changes.
- A story can decline to expand. A world may exist without any story. Presentation consumes accepted facts and labeled claims, and storytelling may offer additional proposed facts.
- The realistic civilization generator is optional and operates only on a requested, appropriate part of a world.

Do not conflate story grammar with a universal story arc. A narrative may be pastoral, legendary, formulaic, fragmented, emergent, mythic, tragic, episodic, observational or nonplot. The same canon may support several narratives. They may be intentionally independent without implying different universes.

### 4.2 Recommended additions to candidate requirements

These are proposals for approval, not edits to the existing spec. IDs below are review-local (REV-NAR) to avoid altering the existing NAR-01–32. They describe observable acceptance examples; none has been executed.

| ID | Candidate requirement | Acceptance criterion |
|---|---|---|
| REV-NAR-01 | Chosen convention | Author requests an ordinary knight-and-dragon narrative; no imposed twist or anti-cliché replacement. |
| REV-NAR-02 | Chosen genre shift | Same fictional history can be initially presented as grounded and later recontextualized by revealing an extraordinary premise; old observations remain intact. |
| REV-NAR-03 | Narrative-device contract | Represent a perspective shift, flashback, ellipsis and optional new scene separately from new world facts. |
| REV-NAR-04 | Narrative restraint | Request no expansion for a settled, quiet interval; no crisis, invented event, or hidden premise is added. |
| REV-NAR-05 | Independent storylines | Two threads can remain separate, and one can conclude without forcing the other toward convergence. |
| REV-NAR-06 | Legitimate resolution and nonresolution | Distinguish narrative closure from duty to explain every mystery; support explicit payoff if the author chooses it. |
| REV-NAR-07 | Viewpoint and disclosure | Different audiences can receive incompatible claims without changing canonical facts; privileged hidden information is not inadvertently disclosed. |
| REV-NAR-08 | Canonical or hypothetical story | A proposed narrative variant may be accepted, branched or discarded without automatically modifying the world. |
| REV-NAR-09 | Bounded completion | Return a complete local tale or world brief with intentional gaps; distinguish unmet requirements and deliberate omissions. |
| REV-NAR-10 | Explicit forbid vs missing | World with no gods remains valid when a character believes in a deity, and rejects a proposal to establish an actual deity. |
| REV-NAR-11 | Actual contradictory constraints | If two locked facts conflict, explain the applicable conflict instead of inventing an unrequested law change. |
| REV-NAR-12 | Stale proposal and revision | A proposal prepared before a later relevant edit must be revalidated or rejected; no silent overwrite. |
| REV-NAR-13 | Generation autonomy | Full random or bounded guided mode can produce a coherent proposal without asking about each field; hard constraints and existing canon remain authoritative. |
| REV-NAR-14 | Graceful no-result | Show an intentionally empty optional expansion differently from failure to fulfill a required choice or generation-budget exhaustion. |
| REV-NAR-15 | Diverse narrative range | Demonstrate conventional heroic, peaceful high fantasy, tragedy, uncanny, empty/cosmic and ambiguous worlds rather than maximizing novelty alone. |

### 4.3 Qualitative fixtures for the first specification milestone

Do not run a simulator. Develop static "golden" authoring examples with declared inputs, allowed results, forbidden outputs, committed facts and open questions. A few surgical examples can make the mechanics testable without deciding an implementation. Suggested fixture set:

| Fixture | Essential distinction | Failure to catch |
|---|---|---|
| Conventional knight-and-dragon | User chooses stable genre and local adventure | Unrequested cosmic twist or mandatory ambiguity |
| Grounded to mythic reveal | Disclosure changes, canon persists | Treating revelation as a retcon |
| Quiet cosmic setting | Vast entities may be indifferent | Mandatory combat or global conflict |
| Hostile cosmic setting | Selected actual extinction or catastrophe | Softening it to save a default town |
| Infinite underground domain | Heterogeneous topology | Enforcing exterior volume from Earth |
| Godless religious culture | Belief versus existence | Secretly creating a deity |
| Unresolved landmark origin | Author-undetermined versus hidden truth | Filling the mystery during expansion |
| Local revision | Lock, change set, dependencies, scope | Redoing unrelated history |
| Independent threads | Closure and intentional nonintervention | Forcing a sequel or convergence |
| Narrative viewpoints | Same facts, different disclosure | Narrative prose quietly becoming canon |
| Optional detail | One compatible human town | City generator required everywhere |
| Impossible constraints | Honest failure | Inventing an exception or relaxing a hard lock |

No fixture is a simulation result. The next spec author could identify a modest subset of initial patterns to fulfill them; exact library breadth is a design choice for review, not a reason to delay all conceptual progress.

### 4.4 Prioritized issue register

| Priority | Issue | Exit criterion |
|---|---|---|
| P0 | B1 — pattern contract | Specify a small typed declarative or hybrid pattern contract with bounded failure and no-op semantics. |
| P0 | B2/B5 — canonical facts and revision | Define authority, scopes, negative assertions, knowledge, change-set and lock behavior in concrete cases. |
| P0 | A1/A3/A4 — optional narrative composition | Define narrative device records and operations; explicitly include retreat, pause, nonintervention and ending. |
| P0 | C1/C2 — first authoring artifact and workflow | Agree a useful standalone world brief plus optional story passage; no 40-control mandatory form. |
| P1 | A2/A5 — artistic range | Expand static examples, including conventional and highly dramatic as well as calm high fantasy. |
| P1 | B3/B4 — scoped laws and history | Define precise behavior for ordinary scoped conditions and qualitative alternatives; defer unrestricted paradox. |
| P1 | B6 — randomizer | Specify weights, exclusions, retries, budget and no-result behavior. |
| P1 | R1 — current authoritative direction | Add a compact decision index; preserve historical research. |
| P2 | C5 — civilization interface | Inspect the existing generator only when integrating; standalone operation first. |
| P2 | Broad content library, presentation formats, advanced planning and game export | Defer until representation and authoring contracts are accepted. |

### 4.5 Proposed foundational principle

**Narrative freedom includes the right to follow convention, break convention, change pace, preserve mystery, and leave a narrative alone.**

The engine should provide opportunities and constraints selected by the author or by the chosen randomizer. It must not treat creative silence, ordinary life or unexplained spectacle as missing simulation or generation work. Narrative artistry includes deciding what not to present or generate. Equally, if the intended story needs action, conflict, resolution or mythical intervention, those are legitimate narrative choices.

### 4.6 Immediate next step

Prepare a short, revised candidate design for the narrative-device layer, canonical operations and authoring workflow using a few concrete examples. This is a focused specification revision, not an additional encyclopedic research cycle or permission to code. When that revision is approved, a bounded implementation planning exercise could determine exact technologies, tests and scope. Do not integrate the human civilization generator until its actual interface and limitations are reviewed. Retain the master as historical research and use a concise current decision register to avoid accidentally reviving the previous civilization-first architecture.

## References consulted for targeted review and device study

[R1] Jason Grinblat and C. Brian Bucklew (2017), Subverting Historical Cause & Effect: Generation of Mythic Biographies in Caves of Qud. Proceedings FDG 2017. DOI 10.1145/3102071.3110574. https://pcgworkshop.com/archive/grinblat2017subverting.pdf ; Jason Grinblat, 2018 GDC session description, https://gdcvault.com/play/1025379/ . The paper and talk describe a bounded history-generation approach.

[R2] James Gurney (2023), How a map led to the Dinotopia concept. Creator account, obtained through search excerpt; direct-open access unavailable. https://gurneyjourney.blogspot.com/2023/06/how-map-led-to-dinotopia-concept.html

[R5] Burkhard Niederhoff (2011; revised 2013), Focalization. The Living Handbook of Narratology. https://www-archiv.fdm.uni-hamburg.de/lhn/node/18.html

[R6] University of Tübingen, Tübingen Working Group Narrative Dynamics in Latin Literature, Time. Institutional summary of narratological concepts. https://uni-tuebingen.de/en/fakultaeten/philosophische-fakultaet/fachbereiche/altertums-und-kunstwissenschaften/philologisches-seminar/research/latin-chair-kirstein/tuebingen-working-group-narrative-dynamics-in-latin-literature/core-concepts/time/

[R7] Henry Jenkins (2004), Game Design as Narrative Architecture. Electronic Book Review. https://electronicbookreview.com/publications/game-design-as-narrative-architecture/

[R8] Verlyn Flieger, On Fairy Stories, Tolkien Estate. Scholarly commentary, not the full original essay. https://www.tolkienestate.com/scholarship/verlyn-flieger-on-fairy-stories/

[R9] Ursula K. Le Guin, The Carrier Bag Theory of Fiction, official author site publication description, not the full essay. https://www.ursulakleguin.com/the-carrier-bag-theory-of-fiction

[R10] W3C, Shapes Constraint Language (SHACL), Recommendation. https://www.w3.org/TR/shacl/ . An example of graph validation concepts; no decision to adopt it.

[R11] Gillian Smith and Jim Whitehead (2010), Analyzing the Expressive Range of a Level Generator. DOI 10.1145/1814256.1814260. Retrieved paper abstract/excerpt. https://doi.org/10.1145/1814256.1814260

[R12] Antonios Liapis, Gillian Smith and Noor Shaker (2016), Mixed-initiative Content Creation, in Procedural Content Generation in Games. Author-hosted chapter adaptation. https://www.antoniosliapis.com/articles/pcgbook_mixedinit.php

Source checking is targeted and not an exhaustive bibliography audit. The artistic and technical implications, examples, acceptance criteria, and recommended architecture refinements are original review proposals. Sources R3–R4 are intentionally not assigned. No human external panel was commissioned, simulations were not performed, and no software was changed.

