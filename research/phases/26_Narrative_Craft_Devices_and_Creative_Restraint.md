# Phase 26 — Narrative Craft, Devices and Creative Restraint

27 December 2026 | Theoretical research continuation of Phases 1–25 and the Professional Design Review

## Executive synthesis

The first twenty-five phases investigated the construction of fictional worlds, their possible histories, mythic premises, semantic relationships, genre composition and author-controlled randomization. The professional design review identified an unfinished responsibility: the engine understands the content available to narrate better than it understands how, why and when to narrate it. The author has clarified that familiar genre conventions and grounded civilizational generation can themselves be useful narrative devices, and that stories must be able to breathe.

**Phase 26 therefore proposes a narrative grammar complementary to, but distinct from, world and historical generation.** Its purpose is to offer ways to experience, organize, develop, withhold and conclude stories without accidentally making every artistic choice an objective fact about the world. It supports conventional as well as unusual narratives, deliberate changes of scale, quiet observation, independent threads, dramatic escalation, irreversible loss, earned reversals and purposeful closure. It does not require narrative activity to justify every entity, location or historical period.

This is a theoretical proposal. It does not implement a device engine, run simulations, perform a narrative-generation benchmark, select a technical stack or modify the existing civilization generator. The design review recommended targeted specification refinement rather than comprehensive development; the following is that refinement for the creative responsibility. The previously proposed canon and transaction contracts remain prerequisites.

## 26.1 — Different creative processes must be supported

The research does not identify one correct method of writing fantasy. Instead, different creative traditions suggest distinct capabilities.

| Precedent | Documented approach or relevant property | Transferable lesson | Limit |
|---|---|---|---|
| Tolkien, On Fairy-stories | Flieger's scholarly account emphasizes creative secondary worlds, recovery, escape, consolation and the favorable unexpected turn [F1] | Wonder can alter perception of familiar life; the emotional shape of a tale matters | Not all fantasy must be consolatory, or use a sudden favorable turn |
| George R. R. Martin, A Winter Garden | Martin describes discovering, discarding and revising ideas while retaining certain intended destinations [F2] | Support a partly planned narrative whose intervening journey remains open | Discovery writing does not eliminate revision or commitments |
| Le Guin, The Carrier Bag Theory of Fiction | Official publication description presents a challenge to heroic and weapon-centered accounts [F3] | Let care, relationships, gathering, ordinary activity and plurality carry narrative | The source is an essay about narrative frames, not an algorithm or ban on heroic stories |
| Le Guin, Always Coming Home | The book combines fictional ethnography, personal narratives and cultural records in diverse forms [F4] | A world can be experienced as a collection of artifacts and voices, not one central plot | A rich anthology still needs coherence of its own |
| Gurney, Dinotopia | Creator account describes using a relief map and chosen biological constraints before developing sapient inhabitants [F5] | A familiar, limited premise can anchor imagination and observational wonder | Not a requirement for scientific plausibility everywhere |
| Sanderson, First Law | Author offers a qualified rule of thumb connecting the audience's understanding of magic to its use in resolving conflicts [F6] | Distinguish mystery-producing magic from magic used to solve a specific problem | The author expressly presents guidelines, not universal laws; mythic intervention remains valid |
| Grinblat and Bucklew, Caves of Qud | State-transition and replacement-grammar techniques retrospectively rationalize selected historical events [F7] | History may be composed from meaningful outcomes without exhaustive simulation | Technique is documented in a specific game's biography generator; it is not a general narrative planner |
| Jenkins, Game Design as Narrative Architecture | Discusses how spaces can evoke, stage and embed stories or permit emergent narrative experiences [F8] | Make places experientially interesting without requiring every visitor to follow a fixed story | A spatial experience and a linear authored story have different affordances |

The distinctions below are design inferences from these works and scholarly frameworks. They are not claims that the creators use the proposed formal model.

### Creative modes as chosen commitments

Using Martin's distinction as inspiration, divide process preferences along a continuum instead of two mutually exclusive author types.

| Creative approach | What can be established early | What can remain flexible |
|---|---|---|
| Planned | Central outcome, selected beats, constraints, ending type | Local staging, incidental characters, presentation |
| Destination-guided | One or several intended destinations | Paths, supporting threads, pacing |
| Discovering | Premise, viewpoint, initial relationships | Goals, outcome, events, arc |
| Observational | Place, participants, experience | Whether any consequential event occurs |
| Curatorial | Canonical corpus, historical materials, selection purpose | Which account to include, order, juxtaposition |
| Episodic | Reusable setting and story form | Each episode's events, ending, length |
| Anthological | Common world or theme | Independent stories, voices, genres and timelines |
| Open composition | Optional premises, chosen limits | Nearly all other choices |

These modes can coexist: a planned knightly romance can have a discovering middle; an anthology might contain one deterministic account and one deliberately unreliable account. They are scope-specific authoring intentions, not physical properties of the world.

## 26.2 — Fundamental distinction: what happened versus how it is told

Narratology distinguishes the chronology and duration of events from the order and attention given to them in discourse; Genette's influential framework includes order, duration and frequency [F9]. Tellability and eventfulness research also distinguishes between occurrence and narrative significance, with individual, cultural and generic context playing a role [F10–F11]. We adopt these as design inspiration, not universal literary rules.

A useful narrative engine should maintain five logically distinct kinds of information. Responsibility boundaries do not demand five separate databases or separate services.

| Layer | Responsibility | Example |
|---|---|---|
| World canon | Existence, properties, accepted relationships and laws | A city has an abandoned astronomical platform |
| Historical canon | Accepted occurrences and state changes | Platform was abandoned two centuries ago |
| In-world testimony | Claims, accounts, perceived or remembered information | A later pilgrim believes a deity abandoned it |
| Narrative composition | Select, arrange, develop or potentially invent events and experiences | A traveler explores the location, then hears the pilgrim's account |
| Narrative presentation | Determines how and when a particular audience encounters material | Begin with the ruin; reveal its earlier function in a flashback |

World and historical canon may live in a shared underlying model. Testimony is a canonical record of an account, not automatically a confirmation of the account's content. Narrative composition can generate noncanonical proposals, or add accepted new events when authorized within a bounded request. Presentation can tell the same underlying story in several ways and need not modify its history.

### Distinguish revelation, change and revision

A narrative can become stranger without the world physically changing.

| Artistic operation | Canon effect |
|---|---|
| Reveal a known fact to the audience | No new world fact; audience disclosure state changes |
| Establish a new fact compatible with accepted world | Candidate addition, accepted by appropriate authoring operation |
| Change reality through a mythic event | New event with explicit effect and scope |
| Present a deceptive account | Establish or reuse a claim; claim's content need not be true |
| Retcon a previous fact | Explicit revision, not a hidden narrative change |
| Leave an unknown mystery intact | No decision about its answer |
| Present an alternate possibility | A noncanonical narrative or a separate authoring branch |

A supposed twist may be only an information operation. If an author generates a world in which the stars are enormous living beings, a story may initially present them as familiar celestial lights. If the initial narration unequivocally asserts that stars are nonliving conventional bodies as objective truth, the device needs a specified unreliable perspective, a later physical transformation or an authorized revision. The engine must not confuse ambiguous appearance with contradictory fact.

## 26.3 — Narrative significance and scale are independent

A huge event need not dominate every story. A minor change can be central to an individual. Tellability scholarship discusses the contextual nature of narrative interest, including tensions among anticipation, knowledge, outcomes and cultural norms [F10–F11]. In this project, avoid treating consequence, spectacle or conflict as a universal intensity score.

The following dimensions are optional descriptive controls rather than mandatory numeric sliders:

| Dimension | Example qualitative range |
|---|---|
| Ontological magnitude | Ordinary, extraordinary, mythic, unbounded |
| Viewpoint proximity | Intimate, household, local, regional, sweeping |
| Stakes within the selected thread | Curiosity, attachment, livelihood, collective future, existence |
| Historical scope | Moment, season, lifetime, epoch, timeless |
| Emotional register | Gentle, comic, contemplative, eerie, joyful, tragic, overwhelming, mixed |
| Disclosure | Direct, partial, controlled suspense, retrospective, ambiguous, unrestricted |
| Event concentration | Sparse, steady, concentrated, episodic, intentionally uneventful |
| Narrative commitment | Open, exploratory, partial plan, destination fixed, fully specified |
| Consequence persistence | Temporary, reversible, lasting, irreversible, unresolved |
| Literal participation | Distant backdrop, incidental encounter, active subject, core causal force |

The same mythic being may be a remote landmark to one protagonist and a direct antagonist to another, provided its actions and temporal scope remain compatible. An uneventful story in an enormous fantasy setting may be exactly what the author requests. Conversely, a grounded story may have catastrophic stakes. Do not infer stakes from entity size or magical capability.

## 26.4 — The narrative-device grammar

A device is a voluntary artistic operation, not simply a reusable world motif. More than one may be appropriate; use none if none adds value. Separate the purpose of a device, its preconditions, the proposed operation and its effects. Allow combinations within a chosen thread or presentation scope without assuming a mandatory sequence.

### Device family A: establishing expectations and changing perspective

| Device | Function | Original application | Boundary |
|---|---|---|---|
| Familiar baseline | Orient the audience through recognizable practices | Fortified crossing, lodging and customary hospitality | No compulsory twist |
| Genre convention | Fulfill expectations of a selected form | Knight accepts a challenge and returns after overcoming it | Do not force subversion to increase novelty |
| Genre hybrid | Combine artistic conventions | A romance experienced through an archaeological travel journal | Not all genre mixtures require literal law changes |
| Contrast | Heighten each of two adjacent qualities | Ordinary breakfast under a vast celestial stair | No required causal connection |
| Scale expansion | Expose a broader context | A small tower is only an entrance to a horizonless realm | Greater scale does not require greater threat |
| Scale contraction | Return from spectacle to something personal | Traveler returns from impossible seas to repair a friend's roof | Personal significance is not diminished |
| Defamiliarization | Show an ordinary practice from an unexpected perspective | A nonhuman observer encounters a marketplace | Do not invent moral superiority or incompetence for any species |
| Recontextualization | Give familiar information a new meaning | Migration signs were also an invitation to distant visitors | Preserve compatible earlier observations |
| Genre shift | A chosen story changes mode or perceived kind | Pastoral account turns into exploration of an impossible world | Can be a presentation change rather than a new reality |
| Genre continuity | Maintain the chosen register throughout | A conventional castle romance remains a castle romance | Familiarity is not a defect |

### Device family B: information, mystery and revelation

| Device | Direction of information | Example | Boundary |
|---|---|---|---|
| Foreshadowing | Earlier cue may acquire later significance | Rare visits to a coast are mentioned before a route is discovered | Only label intended setup when chosen |
| Suspense | Audience anticipates uncertain future outcome | A ship must reach a harbor before winter | Do not secretly fix the outcome unless requested |
| Curiosity | Audience seeks understanding of past or hidden matter | Origin of an abandoned observatory | Answer may remain unknown |
| Surprise | Information changes the audience's expectations | An absent figure returns unexpectedly | A reveal must respect established commitments or explicitly revise them |
| Dramatic irony | Audience and character have different information | Reader knows a letter was never delivered | Do not transfer reader knowledge to character |
| Focal restriction | Present only information appropriate to a chosen view | Traveler sees the surface of an unknowable entity | No requirement to render the entity's perspective |
| Unreliable or partial account | Introduce a claimant's limited, mistaken or distorted view | Two travelers describe the same shadow differently | Claims are not automatically accepted facts |
| Retrospective testimony | Later account conveys a past event | Survivor explains a journey years after it happened | Narrated time and occurrence time distinct |
| Ambiguity | Support multiple coherent interpretations | Strange lights have no established cause | Undetermined does not mean a secret answer already exists |
| Reserved mystery | Preserve explicit prohibition on resolving a question | Maker of an ancient arch remains unestablished | No accidental solution from later expansion |
| Irrelevant mystery | Let a striking but noncentral phenomenon remain background | A floating stone appears on the route | No compulsory mystery thread |

The distinction among suspense, curiosity and surprise has a theoretical basis in narratological studies of action and discourse timing [F10]. The table is an engineering interpretation. A clue can intentionally point to nothing relevant to the current narrative. A withheld fact and an unfixed answer have different semantics. Avoid automatically labeling every conspicuous object as setup.

### Device family C: chronology and rhythm

| Device | Description | Example | Boundary |
|---|---|---|---|
| Scene | Give relatively close attention to an episode | Detailed conversation before a journey | No universal page-to-time ratio |
| Descriptive pause | Extend attention while action is largely suspended | A traveler observes impossible architecture | Pause in discourse does not freeze world physics |
| Reflective pause | Give attention to perception or interpretation | Character considers what a journey meant | Reflection need not produce a new intention |
| Summary | Compress a period | Several uneventful seasons of stewardship | Do not assert more than is established or being authorized |
| Ellipsis | Omit a span from the narrative | Skip from departure to arrival | Omitted time is not necessarily empty |
| Flashback | Present past matter after a later narrative moment | A ruined building prompts an account of its earlier use | No duplicate historical event |
| Flash-forward | Present later information before its normal order | Future chronicler speaks of a current expedition | Label hypothesis or established fact as appropriate |
| Iterative narration | Describe repeated occurrences together | Every spring the ferries returned | Does not create an exact count unless established |
| Repetitive narration | Recount a single event more than once | Several witnesses remember the same storm | Separate accounts from occurrences |
| Alternation | Change thread or focalization | A diplomat's journey, then a household at home | No required later convergence |
| Montage | Associate selected fragments or brief views | Stations along an otherwise uneventful route | May be thematic rather than causal |
| Extended aftermath | Give consequences time to be experienced | Community grieves, repairs and returns to work | Do not introduce a new crisis to keep intensity high |
| Deliberate suspension | Stop or defer development of a thread | A traveler remains absent from the next volume | Distinguish deliberately open from failed generation |
| Closure | End a local story when sufficient | Return home after chosen adventure | Does not terminate the whole world |
| No intervention | Reuse or leave existing content unchanged | A quiet summer stays quiet | Valid positive outcome |

Genette's order/duration/frequency distinctions underpin part of this categorization [F9]. The design does not assume that all modes must appear in every narrative or adopt literary terminology as implementation fields.

### Device family D: relational, dramatic and mythic operations

| Device | Function | Example | Boundary |
|---|---|---|---|
| Attachment | Develop care, belonging or investment | Traveler comes to value a host family | Not obligatory romance |
| Ritual or routine | Provide recurring experience and texture | Annual opening of a bridge | Ritual need not hide a secret |
| Achievement | Create progress without an opponent | Apprentices complete a major craft project | Progress is not inherently dramatic or industrial |
| Obstacle | Introduce a local difficulty | A crossing is inaccessible | Conflict is a chosen device, not an invariant |
| Negotiation | Let parties seek an arrangement | Visitors agree on access to a sanctuary | Refusal and agreement both valid |
| Dilemma | Competing legitimate commitments | A keeper must choose between a voyage and a responsibility | Genuine options, not imposed moral lesson |
| Recognition | A participant comes to understand identity or meaning | A traveler recognizes a previously unknown link | Preserve established identities |
| Reversal | Change expected consequences | A sought reward becomes a burden | Requires suitable prior expectation |
| Tragic turn | Allow meaningful loss or failed effort | A place cannot be restored | No obligatory recovery or consolation |
| Favorable turn / eucatastrophe | Allow a striking unexpected positive reversal | A believed-impossible reunion occurs | Do not remove danger merely because hope is preferred |
| Mythic intervention | An extraordinary force participates | An unnamed presence grants a passage | May be legitimate without conventional explanation; respect world law |
| Symbolic transformation | Make an idea or symbolic act literal | A broken vow becomes a closed passage | Requires chosen mythic premise if effect is literal |
| Reconciliation | Change a relationship | Two communities negotiate a shared holiday | No compulsory resolution of unrelated disputes |
| Persistence | Keep meaningful conditions unchanged | A long friendship endures | Not inherently an absence of interest |

Tolkien's eucatastrophe, as discussed by Flieger [F1], is a particular artistic theory, not a requirement to rescue characters or resolve every ending. Sanderson's published rule of thumb [F6] illustrates a different consideration: magical resolution may benefit from audience understanding of relevant capabilities. A mythic tale can intentionally prefer revelation or intervention; a puzzle-like narrative can prefer established mechanisms. Let the author select the artistic contract.

### Device family E: form, space and texture

| Device | Function | Example | Boundary |
|---|---|---|---|
| Frame narrative | Embed another account within the current account | A host recounts an earlier visit | Preserve narrator layers |
| Chronicle | Select historically important anchors | Record successive stewardship of a monument | Not complete annual simulation |
| Personal account | Present a lived perspective | Traveler describes a quiet journey | Personal beliefs do not automatically revise facts |
| Fictional artifact | Reveal or imply culture through a record | Local instructions or commemorative inscription | May have an uncertain author |
| Evocative environment | Place itself suggests experiences | Old steps worn by generations of use | No mandatory plot clue |
| Embedded history | Evidence allows a reader to reconstruct some events | Layered stone and dated repairs | Evidence can be incomplete |
| Exploratory staging | Offer routes and situations for discovery | Several paths surround a strange sanctuary | No forced order unless selected |
| Anthology | Tell many coexisting stories | Independent accounts of coastal life | No forced convergence |
| Thematic echo | Recurring image or concept across threads | Same color marks unrelated ceremonies | Thematic association is not causal ancestry |
| Atmosphere | Sensory or emotional character | An empty illuminated landscape | No event required |
| Digression | Momentarily leave a central thread | Observe a craft process or a new custom | No automatic payoff |
| Negative space | Leave unused places or unexpanded relations | Map shows uncharted sea | Unexpanded is not nonexistent |
| Open horizon | Conclude while implying more | A traveler leaves a distant realm unexplored | No obligation to generate the sequel |

Jenkins's distinctions about spatial and embedded narrative [F8] are especially transferable to an engine that can produce places and experiences rather than only stories. Le Guin's multi-form fictional ethnography [F4] and Gurney's visual world construction [F5] reinforce the value of nonplot forms. These references suggest opportunities, not a standard all works should follow.


## 26.5 — A proposed compositional device contract

The professional review called for enough precision to move from vocabulary to behavior. The following is deliberately a conceptual information contract, not a selected database schema, scripting language or execution system.

| Field | Purpose |
|---|---|
| Stable device identity and version | Permit reproducible reference without freezing future library improvement |
| Artistic purpose | What experience it may support, rather than what it is required to achieve |
| Applicable forms | Story, episode, passage, atlas, myth, chronicle, environmental artifact or other |
| Scope | Narrative project, thread, viewpoint, interval, presentation or bounded world region |
| Required roles and bindings | Referenced events, characters, places, beliefs or proposals; many may be absent |
| Preconditions | Established knowledge, author permissions, available references, relevant world facts |
| Optional conditions | Preference, desired register, genre convention, budget |
| Operation category | Select, order, compress, juxtapose, withhold, repeat, propose event, revise (explicit), branch, conclude, no-op |
| Canon authority | Read-only view, noncanonical exploration, proposed world-state addition, authorized revision |
| Disclosure effect | Specify whose information changes and when; distinguish narrator/character/audience |
| Narrative effect | Change the thread's presentation, add optional scene, alter perceived information, add a deliberate promise or conclude |
| Open questions | What remains unresolved, withheld, or protected from invention |
| Dependencies | Accepted statements or devices required for a proposed effect |
| Completion and failure | What is sufficient, what constitutes valid no-op, what requires explanation or another choice |
| Provenance | Source analogy, author intent, original pattern or another versioned device |

Each instantiated device should refer to actual world references or explicitly proposed ones. Failing to match prerequisites is not permission to invent the needed facts. If a choice is optional, no match may legitimately yield no action. If necessary to the requested narrative, distinguish a missing prerequisite, an actual inconsistency and an exhausted generation budget. Report a limitation rather than falsely declaring a desired combination impossible.

### Representative contract: mythic-scale revelation

Purpose: let a narrative begin grounded and reveal a more extraordinary context at a chosen moment.

Scope: a selected narrative thread and audience view.

Bindings: a familiar location, established feature or proposed extraordinary fact, previous observations, reveal moment.

Preconditions: an established or permitted extraordinary fact exists; earlier assertions are compatible with a limited viewpoint or with an explicit known exception; reveal is appropriate to the selected experience.

Operation: arrange the appearance of an ordinary location and later encounter, select relevant information and change the audience's disclosure state. If the extraordinary fact is not yet established, create a separate proposal rather than silently confirming it.

No-op: if the author requested a conventional narrative without this shift, or if the feature is better left outside the thread, retain the original form.

Failure: a prior accepted objective statement contradicts the proposed revelation and cannot be reconciled by scope, view or a declared law. Do not manufacture an exemption, ascribing the discrepancy to an unreliable narrator without authorial permission. Offer a branch or revision proposal.

Completion: the audience understands or experiences the chosen larger context; no obligation to resolve its origin, discover its entire history, escalate the stakes or generate another twist.

### Representative contract: unobtrusive rest

Purpose: sustain an atmosphere or allow a thread to remain at rest.

Scope: specified passage, thread, place or interval.

Preconditions: generation request permits quiet continuation or deliberately omits further content. No pending author requirement is falsely presented as fulfilled.

Operation: select an established scene or routine, compress or omit an interval, retain an open question, or do nothing. A new ordinary scene may be proposed if permitted; it need not introduce a new high-impact event.

Forbidden effect: generate a threat, hidden antagonist, prophecy, explanatory lore, or ending merely to make the output seem more productive.

Completion: rest or nonintervention chosen and documented where useful. Unexplored history and independent threads remain available.

### Representative contract: retrospectively construct a historical account

Purpose: give an established feature or historical endpoint a narratively interesting account without requiring simulation.

Preconditions: author allows elaboration in the relevant period; accepted facts and explicit mysteries are preserved.

Operation: select plausible or mythic antecedents from eligible patterns, propose additions or produce an in-world account explicitly identified as disputed/unknown. A fictional account is not automatically objective history.

Failure: any necessary answer is protected as permanently undetermined; stop or create an account that does not settle it. A proposed antecedent conflicts with existing events; rebind, branch or report conflict.

Completion: the requested account is intelligible on the chosen terms. It need not describe every step, prove conventional physical feasibility, or resolve all alternative accounts.

## 26.6 — Knowledge, perspectives, and restraint

Focalization concerns selection and restriction of narrative information, and narratologists distinguish it from related concepts of point of view [F12]. This matters when the engine has access to information beyond a given story's narrator. Five independent questions apply to a candidate piece of information:

1. Is it established in world or historical canon?
2. Is it known, believed, misremembered, inferred or unknown to a relevant in-world observer?
3. May the narrator or selected mode of narration use it?
4. Has the current audience already been shown it, and in what form?
5. Is further explanation authorized, optional, expressly reserved or forbidden?

A powerful creator being might be accepted canon and hidden from a local character. A priest might confidently describe an entity whose existence is deliberately unsettled. An audience might read contradictory accounts without being told which one is true. Omniscient narration may have broad access, but does not imply everything must be disclosed. Authoring systems may preserve hidden facts; player-facing or viewpoint-limited descriptions must not inadvertently reveal them. An author-facing world brief and an in-world field journal can expose different subsets of the same source material.

### Not every fact is a promise

There are at least four different ways a detail can acquire narrative status:

| Status | Meaning | Allowed evolution |
|---|---|---|
| Incidental / atmospheric | Detail has no declared future function | May remain incidental forever |
| Optional thread | Potentially interesting possibility | May be developed, set aside or declined |
| Deliberate setup | Author selects a future significance or payoff expectation | Can fulfill, transform, defer or explicitly relinquish expectation |
| Explicitly reserved mystery | Answer is intentionally not established or not available to selected perspective | Preserve stated reservation; do not reinterpret it as a task |

A device that marks setup should create an optional trace of the intended expectation. Only track a payoff obligation if the creator asked to have one; even deliberate setup can be left ambiguous, subverted, deferred or openly relinquished by choice. Avoid a mechanical rule that every striking feature must become significant later. A dragon over the mountains can simply be visible scenery; an unused road can simply be an unused road. Not all loose ends are equal. An unfinished required authoring task is a different state from a completed open-ended story.

### Independent threads and local closure

A narrative thread is a selected continuity of experience, not necessarily a quest or objective. It can cover a household routine, an exploration, an entire political transition or a brief observation. A thread might be dormant, open, offered, unresolved by intention, complete, intentionally abandoned or edited into another branch. These are proposed descriptive states, not intended as an exhaustive lifecycle or required status machine.

Two threads can share a location but not an event. One can end while another continues. Several can coexist in the same accepted history without intersecting. Cross-thread effects matter only when the stories actually share facts, actions or consequences. Never force connections simply to unify a graph. In anthology mode, each constituent may choose a different narrative register and ending. In a singular romance, the author may prefer strict continuity of tone and viewpoint. Both are valid.

## 26.7 — A narrative composer that can stop

The previous specification already provides manual, guided, weighted, complete random, variation, expansion and refinement authoring modes. Narrative composition adds distinct operations available under the same author controls, not another required product.

| Operation | Typical instruction | Result |
|---|---|---|
| Tell | Tell a journey through this established place | A selected view based on accepted material |
| Compose | Construct a short knightly romance in this locality | A bounded proposed story and any new necessary facts |
| Continue | Continue this thread, gently or dramatically | A next passage or event proposal, within existing constraints |
| Elaborate | Explore how the character experiences this scene | Additional view or bounded proposed detail |
| Reframe | Present the same encounter as a myth or through another witness | New discourse/account or a labeled fictional retelling; no automatic event duplication |
| Rearrange | Begin with the ending, then revisit the beginning | Change discourse order, not chronology |
| Vary | Give me a different ending | Noncanonical proposal or separate branch |
| Hold | Do not advance the story; let the moment breathe | No event advance; optional description or pause |
| Conclude | Finish this story, leaving the world intact | Local closure, not global closure |
| Leave alone | The current material is sufficient | No generation required |

In full-random authoring, eligible device selection is conditioned by requested scope, user constraints, current thread, style, story form, accepted facts and remaining creative latitude. A voluntary device need not be sampled at all. Avoid assigning a universal event-density target, emotional curve, reveal frequency, story length, numerical scale or novelty requirement. Some authors might explicitly request a formulaic structure or tightly controlled three-act arc; then it is a chosen constraint. Others may want a meandering chronicle, antiplot or standalone panorama.

A compact device proposal can support optional story guidance: what it may do artistically, what accepted material it references, what it would add, and what it would leave open. An author can permit delegated creative construction of a whole bounded narrative, not approve each device individually. When generating into accepted canon outside the chosen scope, unresolved lock conflicts or irreversible revisions require a decision. The user should be able to accept a whole story proposal or explore it without commitment. Device selection itself does not decide canon authority.

### When should the engine add more?

A useful qualitative decision framework:

- Continue if the user requests continuation or the current authorized generation job has an unmet, relevant creative requirement.
- Deepen when attention to an existing detail or relationship would satisfy the request better than adding a new entity or event.
- Pause or omit if further events would undermine the chosen pacing or disclose protected material.
- Propose an alternative when multiple attractive possibilities exist and the author wants choices.
- Stop when the requested artifact is complete, when the user requests restraint, or when no permitted continuation adds value within the selected scope.
- Explain rather than silently force an output when a required element is incompatible with locked canon.
- Preserve choices already made; do not keep revising a finished story in search of a higher creativity measure.

These are design criteria, not an automated judgment that artistic quality can be objectively optimized. The user may intentionally direct the engine to keep developing from the current narrative. Quietness must never become a new compulsory style bias.

## 26.8 — Common world, different artistic outcomes

The following hand-authored fixture is independent of the existing civilization tool. It demonstrates novel combinations and familiar forms with the same core canon. No tool generated or tested these narratives.

### Shared world: The Ring of Oren

A coastal country of farms, workshops, small fortified towns, and ferry crossings occupies an immense ring. The ring has an exterior horizon visible from only a few routes. A vast being beyond that rim can reshape its surroundings but does not participate in the known settlements' affairs. Its relation to the ring's origin is intentionally left undetermined. An abandoned tide staircase is visible from one harbor. An old local account claims that the structure was built by a ruler who lived before written records, but its author is uncertain. A spring celebration has persisted for many generations. No centralized plot, future catastrophe or definitive divine system is established. The world may eventually be elaborated in any of those directions if the author permits.

### Narrative A: conventional knightly adventure

An envoy travels to a town to keep an obligation to a family. The author opts for a familiar obstacle: a dangerous creature threatens a ferry route. A creature, threat and resulting adventure are new proposed local facts, not inevitable consequences of the immense being. The knight protects the road, completes the obligation and returns. The mythic being is never encountered; the harbor stair is incidental scenery.

Artistic policy: conventional heroic structure, selected dramatic arc, direct action, local stakes, satisfying end. This is not a failure to use high fantasy. No compulsory recontextualization would be added.

### Narrative B: gradual expansion of perceived reality

A traveler begins in the same country, stays at a modest inn and hears uncertain stories of the tide staircase. The account leaves room for the audience to assume familiar geography. In a later episode the traveler crosses the exterior rim and sees the immense being beyond it. The scene communicates scale, not immediate danger. The traveler returns with a different understanding of the country. The ring's origin remains unknown.

Artistic policy: familiar expectations, controlled disclosure, expansion and contraction of scale, wonder, open horizon. The audience's knowledge changes; the world need not. The traveler may never have had a particular false belief, so do not invent a belief as a prerequisite to the reveal.

### Narrative C: culture without a plot

Several short observations document preparations for the spring celebration: a meal, an apprentice's work, the arrival of visitors, a song remembered by an elder. A distant sight of the being or the tide staircase is optional background. The story stops after the gathering. There is no oath of destiny, menace, forced hidden meaning or central antagonist.

Artistic policy: observational, environmental texture, ordinary relationship, iterative narration, gentle closure. If the requested output is a fictional ethnography rather than a linear story, organize entries thematically instead.

### Narrative D: psychological or gothic reinterpretation

A character visits the coastal town and becomes preoccupied with the abandoned stair. The old account conflicts with later stories. A high level of uncertainty and a narrowly limited viewpoint create unease. The author can choose supernatural intervention, actual danger, mundane explanation, or unresolved experience. The entity beyond the rim need not be the cause of the encounter.

Artistic policy: withholding, limited focalization, conflicting testimony, optional suspense. The reserved origin remains unresolved; the narrative can conclude while the broader question persists.

### Narrative E: historic tragedy or recovery

The author chooses a past local disaster that ended use of one ferry crossing. This is a proposed historical addition subject to chronology and existing commitments. A chronicler narrates its effect on a family, then describes generations of continued life. The story may end tragically for the family while the society recovers, or it may explore an unexpected reunion. No automatic planetary catastrophe occurs.

Artistic policy: tragedy or consolation selected, variable narrative rhythm, aftermath, legacy. Disaster belongs to the specified event and scope; it is not a universal era property.

### Narrative F: a world without a story

Present only a regional atlas entry, the mythic premise, the uncertain account and the available routes. No named protagonist, history of every farm, impending apocalypse or next action is needed. A further character-driven story may be requested later, but the current artifact is complete.

### What this fixture establishes and does not establish

The exercise demonstrates the proposed semantic distinction between existing canon, optional new world events and narrative presentation. It establishes no statistical diversity result and proves no implementation. It also exposes an important tension: composing multiple narratives independently is easy at the conceptual level but becomes more demanding when new actions are committed into shared canon. A local disaster or new creature must coexist with already accepted historical claims or be separately branched. This reinforces the earlier professional review's revision contract. A compelling story is not an exemption from author authority.

## 26.9 — Device interactions and anti-patterns

Devices may reinforce, constrain or counterbalance each other. Do not treat co-occurrence as a rigid recipe. The following are design examples of possible combinations, not probabilities.

| Composition | Useful interaction | Possible failure |
|---|---|---|
| Familiar baseline + gradual revelation + quiet return | Wonder becomes legible through contrast | Escalating repeatedly after the intended reveal |
| Curiosity + unreliable accounts + reserved mystery | Multiple readings of an unknown origin | Inadvertently confirming one account as objective truth |
| Suspense + summary + later scene | Focus attention on selected stakes | Compressing away an experience the author specifically wanted |
| Routine + thematic echo + anthology | Cultural texture across independent episodes | Claiming every repeated motif traces to one creator |
| Mythic intervention + eucatastrophe | Favorable reversal in an appropriate fairy-tale mode | Arbitrary rescue in a form premised on established problem-solving |
| Conventional quest + closure | Confident fulfillment of chosen genre | Replacing it with anti-cliché cosmic mystery |
| Tragedy + aftermath + persistence | Experience loss without mandatory end of civilization | Resetting consequences or manufacturing universal decline |
| Environmental storytelling + no quest | Place communicates history and wonder | Inserting a puzzle, combat encounter or exposition in every location |
| Quiet interval + eventual dramatic episode | Rhythm across selected threads | Treating either calm or action as ethically or artistically preferable |

The engine must support a story that breaks its apparent genre intentionally, but not assume every conventional premise is a setup for subversion. It must make room for silence, but not automatically flatten action. Storytelling and authoring are complementary freedoms.

## 26.10 — Proposed acceptance fixtures (not executed)

These are candidate behavioral requirements supplementing NAR-24, NAR-25, NAR-32 and the professional review's proposed REV-NAR requirements. IDs here are phase-local, not approved requirement identifiers. Their scope is creative contract, not a complete testing plan.

| ID | Hand-authored expected behavior |
|---|---|
| P26-01 | Present the same accepted event as a scene, summary and retrospective testimony; preserve event identity and occurrence count. |
| P26-02 | A flashback changes disclosure order rather than history; a new account may be separate from the underlying fact. |
| P26-03 | A limited viewpoint does not reveal author-only knowledge unless the creator deliberately changes view. |
| P26-04 | A reserved undetermined origin remains undetermined despite a narrator, external elaborator or invented testimony. |
| P26-05 | A conventional genre request is satisfied without forced deconstruction or novelty. |
| P26-06 | A requested shift from grounded narrative to mythic revelation preserves earlier compatible facts, or explicitly identifies an actual canon conflict. |
| P26-07 | An incidental extraordinary landmark may stay incidental through completion. |
| P26-08 | An ellipsis leaves omitted time unspecified rather than falsely confirming there were no events. |
| P26-09 | A quiet interval can be narrated without introducing conflict, an eventful twist or repeated prompts to continue. |
| P26-10 | The author can ask for a genuine dramatic or tragic continuation without the system forcing calm or recovery. |
| P26-11 | Two independent threads can finish at different times and never converge. |
| P26-12 | An alternate story ending does not overwrite the accepted history; explicit acceptance or branching is necessary. |
| P26-13 | A selected mythical intervention may resolve a conflict under the relevant artistic and world-law contract; no universal physical explanation is required. |
| P26-14 | Completion of a bounded story creates no obligation to settle all world mysteries or generate the next story. |
| P26-15 | An optional no-op is distinguishable from inability to fulfill a required creative constraint. |
| P26-16 | A whole guided/random story can be proposed under delegated creative authority without seeking approval for every incidental choice; existing constraints remain enforced. |
| P26-17 | A narrative can be an atlas, cluster of fictional accounts, no-plot observation or a conventional arc; each is assessed relative to its selected form. |
| P26-18 | The independent narrative engine can generate and present the shared fixture without invoking a realistic city/civilization generator. |

Later evaluation should assess semantic correctness and authorial usefulness separately from artistic quality. Compare representative stories with name changes hidden where meaningful, but do not use one numerical measure to claim aesthetic success. A reader or author may legitimately prefer a very familiar tale. Qualitative assessment must consider the requested artistic aims and not assume that surprise count, event density, output size, or conflict intensity correlate with quality.

## 26.11 — Proposed principles and next decision

1. World existence is not contingent on narrative use.
2. Narrative composition and presentation are distinct from canon.
3. Narrative freedom includes chosen convention, deliberate subversion, suspense, quietness, conflict, mystery and closure.
4. The size of an event and its narrative significance are independent.
5. A story may select, withhold, skip, repeat, juxtapose or newly propose material; these operations have different authority.
6. A quiet interval, concluded story, unused detail or intentionally unknown question is a legitimate outcome.
7. A competent engine can decide to preserve or not expand material under the user's chosen scope.
8. Multiple narratives can coexist within the same setting without compulsory convergence.
9. No selected artistic device implies automatic permission to rewrite facts.
10. Creative quality remains a human judgment, and constraints should serve the chosen experience.

The proposed new responsibility belongs within the existing composition-library, composer, world-model, validation and presentation boundaries; it does not require additional deployment services. In the next specification step, reconcile the professional review's P0 concerns with this device grammar, particularly the minimal pattern contract, canon/proposal distinction, scoped constraints and authoring interface. A bounded world brief and optional scenes are suggested first acceptance artifacts; the user has not approved a development architecture. No more historical simulations are needed at this stage. More genre/device research can later target measured gaps rather than continue broad collection for its own sake.

## References and scope

[F1] Verlyn Flieger, On Fairy Stories, Tolkien Estate. Scholarly commentary on Tolkien's essay and theory of eucatastrophe; not treated as the full original text. https://www.tolkienestate.com/scholarship/verlyn-flieger-on-fairy-stories/

[F2] George R. R. Martin, A Winter Garden (8 July 2022). Author's account of his process of planning, discovery and revision. https://georgerrmartin.com/notablog/2022/07/08/a-winter-garden/

[F3] Ursula K. Le Guin, The Carrier Bag Theory of Fiction, official publication description. https://www.ursulakleguin.com/the-carrier-bag-theory-of-fiction

[F4] Ursula K. Le Guin, Always Coming Home, official book description and edition information. https://www.ursulakleguin.com/always-coming-home-book

[F5] James Gurney, How a map led to the Dinotopia concept (19 June 2023), creator account retrieved through a search excerpt. https://gurneyjourney.blogspot.com/2023/06/how-map-led-to-dinotopia-concept.html

[F6] Brandon Sanderson, Sanderson's First Law, author essay. https://www.brandonsanderson.com/blogs/blog/sandersons-first-law

[F7] Jason Grinblat and C. Brian Bucklew (2017), Subverting Historical Cause & Effect: Generation of Mythic Biographies in Caves of Qud. FDG 2017. DOI 10.1145/3102071.3110574. https://pcgworkshop.com/archive/grinblat2017subverting.pdf

[F8] Henry Jenkins (2004), Game Design as Narrative Architecture, Electronic Book Review. https://electronicbookreview.com/publications/game-design-as-narrative-architecture/

[F9] Time, The Living Handbook of Narratology, particularly its discussion of Genette's categories of order, duration and frequency. https://www-archiv.fdm.uni-hamburg.de/lhn/node/106.html

[F10] Tellability, The Living Handbook of Narratology, including discussion of suspense, curiosity, surprise and context. https://www-archiv.fdm.uni-hamburg.de/lhn/node/30.html

[F11] Event and Eventfulness, The Living Handbook of Narratology, especially its discussion of the contextual point of narration, tellability, deviation and evaluation. https://www-archiv.fdm.uni-hamburg.de/lhn/node/39.html

[F12] Burkhard Niederhoff, Focalization, The Living Handbook of Narratology, 2013 revised version. https://www-archiv.fdm.uni-hamburg.de/lhn/node/18/revisions/211/view.html

The source review draws on retrieved creator accounts, publication descriptions, scholarly entries and paper excerpts. It is not a systematic literature review, a comprehensive narrative-device taxonomy of all cultures, or a full-text verification of every preceding phase. The device tables, proposed operations, fixture, acceptance criteria and architecture implications are original design inferences. No simulation, computational generation experiment or implementation was performed.

