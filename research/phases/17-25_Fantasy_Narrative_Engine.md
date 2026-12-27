# The Independent Fantasy Narrative Engine
## Research phases 17–25: compositional worlds, mythic history and authoring control

**Status:** theoretical research and candidate specification, December 2026. This installment responds to the author's clarification that a historically grounded human city/civilization generator already exists. It does not presume knowledge of that generator's implementation, interfaces or capabilities beyond that statement. No code, simulation, database migration or integration has been performed. The proposed narrative engine must stand alone. The prior sixteen research phases remain valuable as optional knowledge about civilizational detail, not a compulsory generator pipeline.

### Executive findings

1. Fantasy is a space of composable fictional premises rather than a progression from realism to increasing magic. A premise may be a physical fact, a mythic law, an unexplained spectacle, a social arrangement, a theme or an authorial convention. These are different kinds of commitments.
2. The primary output is a world with durable identities, relationships, histories, mysteries and possible experiences. A plot is an optional view or extension of that world, not its reason for existence. No war, protagonist, prophecy, antagonist, apocalypse, moral conflict or civilization is compulsory.
3. A narrative grammar assembles meaningful structures; a persistent world graph records what has been established. A research graph stores evidence about real works. Do not conflate any of the three.
4. Generate forward from premises, backward from desired spectacles and outward from existing entities. Historical explanation may be created after a feature is chosen, provided it is compatible with facts already established. Authoring order is not in-world chronological order.
5. Heterogeneous reality is foundational: planes may disagree about time, identity, mortality and space. Not every entity has a body, material needs, political ambition or even agency. Powerful entities need not participate in mortal affairs. Infinite settings require finite descriptions, not finite fictional size.
6. Compatibility checking should distinguish contradictions within a scoped fictional canon from surprising combinations of genres. The latter are a creative resource. Do not score everything against Earth's physical or historical laws.
7. The composer must provide manual, guided, partial, weighted, fully random and variation modes using the same library. Preserve locked facts, distinguish unselected from explicitly absent, and support local exceptions and unresolved mysteries.
8. Completeness means an extensible language able to represent new kinds of fantasy, not a claim to have enumerated every possible story. A finite library can be richly compositional but does not prove coverage of an unbounded creative domain.
9. The realistic civilization generator is an optional external elaborator. It may be useful for grounded local detail inside high fantasy, but it must not become a gatekeeper for impossible premises or a required dependency.
10. The first implementation, when authorized, should validate creative range and authoring reliability before attempting dynamic simulation, elaborate UI, exhaustive content or continuous histories.

### Method and evidence boundaries

This is a targeted comparative study of author/developer accounts, official descriptions of fictional settings, narratology and procedural-generation literature. The numbered sources at the end identify the basis for media and theoretical claims. Much of the following is original design inference: the proposed records, controls, grammars, worked worlds and acceptance cases are not features claimed to exist in cited games. The cited sources were consulted through retrieved pages, descriptions and abstracts, not exhaustive rereadings of each work. Historical and contemporary examples represent selected Western fantasy traditions and relevant cross-cultural influences, not a universal classification of human storytelling. Illustrative worlds are handcrafted thought experiments; no sampling, program execution or empirical validation was undertaken.

## Phase 17 — Independent narrative-engine theory

### 17.1 What is being generated?

A world is not a story outline. It can accommodate histories which will never be told and places no protagonist will ever visit. It can also support several incompatible stories about the same actual events. Marie-Laure Ryan's possible-worlds approach offers a useful distinction between a storyworld's actual state and the alternative states represented by characters' knowledge, desires and imaginations [N1]. This does not mean every story needs an actual alternate dimension. It means the representation should make it possible to distinguish what exists, what a character believes, what a character wants, and what might have happened.

The earlier research established material relations, maintenance, social agency, cultural inheritance and multiple scales. Those mechanisms remain appropriate wherever desired. But a creator who wants a vast aerial kingdom can first create it, specify a few facts and only later decide whether its farms, markets or workshop traditions need detailed elaboration. A plane where people exist as recollections may not have agriculture or a city in a conventional sense. An empty cosmology may have no mortal inhabitants whatsoever. The narrative engine is complete for its purpose even when the historical engine contributes nothing.

| Product | Primary question | Required output |
|---|---|---|
| World composition | What exists, and how does it relate? | Persistent canon, open questions, geography or topology, entities |
| Mythic history | What changed, what persisted, what is remembered? | Ordered and partially ordered events, inherited features, accounts |
| Narrative opportunity | What might be worth experiencing? | Optional perspectives, situations, discoveries, character intentions |
| Story composition | What sequence should a particular audience experience? | Optional selected events, discourse order, viewpoints, endings |
| Civilizational elaboration | What detailed material and institutional circumstances support a place? | Optional grounded local descriptions and data |

The first three belong naturally to the narrative engine. The fourth can be an optional subsystem rather than the center of the product. The fifth belongs to the user's existing generator or other optional tools. This is a proposed responsibility split, not a finding about the existing code.

### 17.2 Four complementary generation directions

| Direction | Starting point | Operation | Example |
|---|---|---|---|
| Premise-first | World-defining possibility | Elaborate consequences | Gravity is local to islands; cultures may navigate between them |
| Outcome-first | Desired feature or historical endpoint | Construct compatible antecedents | A gate stands in an ocean with no shore; invent or leave open its origin |
| Entity-first | Person, place, concept or artifact | Grow meaningful neighborhoods | A god collects songs; discover relations with singers and silent places |
| Theme-first | A desired experience or tension | Select motifs and arrangements | Transience expressed through festivals, names and brief seasonal portals |

The developer of Caves of Qud describes generating historical events first and then rationalizing them, avoiding the need to build a full historical simulation for that purpose [N2]. This provides a practical precedent for outcome-first generation. Do not infer that Qud contains no simulations: its own press kit describes a mixture of authored and simulated content [N3]. The lesson is to choose the method appropriate to the desired artifact. A coherent past may be constructed retrospectively rather than calculated minute by minute.

An outcome-first rule cannot arbitrarily invent an antecedent that invalidates existing canon. If an established monument predates a given empire, the empire cannot be its original builder unless a relevant time premise or explicit revision is introduced. It may be its discoverer, custodian, restorer or namesake. Explanations should be constrained by known facts, not used as excuses to evade them.

### 17.3 Distinguishing world facts from authorial objectives

A theme of grief is not an in-world physical force unless an explicit premise makes it one. A cozy tone does not mean no death has ever occurred; it sets a presentation and experience preference. A desire for enormous buildings does not require every culture to construct monuments. A mythic prophecy can be an established force, a character's sincere belief, a fraudulent document or an unanswered question. A story in which destiny always wins is not equivalent to a setting with a law making all destinies inevitable.

Represent at least five levels: (a) fictional ontology, (b) events and state, (c) knowledge and interpretation, (d) authorial preferences, and (e) presentation or discourse. Rules should declare which level they affect. This prevents a generated aesthetic from rewriting reality, a narrator from accidentally becoming omniscient, or a character's belief from becoming objective truth.

### 17.4 Creative economy and stopping conditions

Unlimited semantic expansion is a danger. If every temple requires a god, every god requires parents, every parent requires a realm and every realm requires ten historical ages, the engine cannot stop. Give each expansion a reason: satisfy a requested fact, resolve a necessary dependency, create a distinctive experience, or fill an explicitly requested area. Optional relations may remain unexpanded. Infinite fictional landscapes can have a finite representation: a topological rule, a few anchors, and a description of how further details may be authored. Do not equate ungenerated with nonexistent.

A finished first-pass world might consist of one governing premise, three locations, four major entities, five historical anchors, two open mysteries and three possible experiences. A user who wants a single enchanted garden need not create an empire. A user who wants a multiverse may begin with only a handful of worlds and relationships. Completion is relative to the requested scope.

**Phase 17 conclusion:** adopt a world-centered, graph-based, multi-directional authoring model as the recommended theory. Retain historical simulation as an optional generation technique, never a necessary explanation of all fictional reality.

## Phase 18 — A comprehensive, extensible fantasy taxonomy

### 18.1 Why a genre tree is insufficient

Genre labels mix different dimensions. Dark fantasy may describe tone, morality, aesthetic or setting. Sword and sorcery suggests an adventure tradition, scale and emphasis rather than a single cosmology. High fantasy is used in different ways; this project distinguishes extraordinary ontology, mythic scale, magic access and stakes rather than settling the literary terminology. A work may be high fantasy in ontology, domestic in focus, peaceful in its current condition and tragic in one historical period.

Folklorists use tale-type and motif classification to index recurring narrative elements. The Aarne–Thompson–Uther tale-type index and Thompson's motif index illustrate distinct levels of classification [N4]. Neither is a universal story generator, and classifications reflect their collection histories. Borrow the distinction between recurring components and larger arrangements; do not import their numbering, cultural assumptions or copyrighted datasets wholesale. The following taxonomy is a new engineering-oriented classification.

### 18.2 Composition axes

Each axis has its own range, scope, default policy and compatibility semantics. Multiple values are often appropriate. The examples below are a seed library, not an exhaustive ontology.

| Axis | Example options | Scope / important distinction |
|---|---|---|
| Ontological departure | Earth-like; enchanted; mythic; contradictory within declared contexts; conceptual; unknown | Realm or world; not the same as frequency of magic |
| Mythic magnitude | Household; landmark; regional; continental; planetary; cosmic; unbounded | Scope of existence/effect, not stakes |
| Setting topology | Planet; disk; world tree; nested realms; infinite landscape; islands in void; folded interior | Realm and connections |
| Creation | Uncreated; emergent; spoken; dreamed; crafted; born; formed from prior being; disputed | Origin may be deliberately open |
| Ontological stability | Fixed; episodic change; cyclical; observer-dependent; conditional; discontinuous | State transitions, not prose inconsistency |
| Time | Linear; branching; cyclic; stopped; reversed locally; eternal present; partially ordered | Per realm and event |
| Death | Final; reincarnation; afterlife; dissolution; transformation; reversible; unavailable; disputed | Per entity kind and realm |
| Identity | Bodily; soul-based; distributed; name-based; role-based; mutable; collective | Persistence and transformations |
| Divinity | Absent; hidden; remote; resident; deceased; emergent; competing; unknowable | Existence separate from belief |
| Divine function | Creator; custodian; embodiment; witness; ruler; wanderer; uninterested | Not a required moral hierarchy |
| Divine intervention | None; rare; covenant-bound; routine; unpredictable; direct law change | Ability, desire and jurisdiction separate |
| Magic source | Innate; environmental; artifact; ritual; divine; linguistic; emotional; learned; unknown | Can coexist across traditions |
| Magic predictability | Repeatable; conditional; probabilistic; singular; mysterious; inconsistent by explicit law | Local and observer-scoped |
| Magic accessibility | None; restricted; professional; widely learned; spontaneous; species-specific capacity | Distinct from prevalence and scale |
| Magical application | Domestic; artistic; medical; transport; construction; martial; metaphysical; no practical use | May be entirely absent |
| Sapience | None; humans; multispecies; animals; landscapes; artifacts; concepts; distributed minds | Not all entities require intelligence |
| Physical form | Biological; constructed; spectral; elemental; colossal; changing; incorporeal; indeterminate | Not culture or moral nature |
| Power structure | Relatively symmetric; asymmetric; domain-specific; incomparable; unlimited by known rules | Not universal combat statistics |
| Power participation | Active; intermittent; dormant; indifferent; absent; attention-triggered | Independent from magnitude |
| Ecology | Conventional; altered; fantastical; self-generating; supernatural; not applicable; unknown | Do not assign food chains universally |
| Geography | Terrestrial; aerial; aquatic; subterranean; mobile; infinite; living; nonspatial | Multiselect; can be nested |
| Architecture | Ordinary; monumental; colossal; organic; manifested; inherited; impossible; absent | Size does not specify origin |
| Technology | Handcraft; mechanized; magical; biological; ancient remnants; asymmetrical; unspecified | Portfolios, not universal ladder |
| Material detail | Sketch; qualitative; historically elaborated; impossible/unsupported; none needed | Authoring request, not world law |
| Civilization | Absent; sparse; mobile; local; distributed; regional; planetary; interplanar | No default state or empire |
| Social arrangement | Household; guild; assembly; realm; autonomous network; divine relationship; unfamiliar | Multiple overlapping memberships |
| Cultural form | Folkloric; ritual; learned; nomadic; cosmopolitan; isolated; hybrid; unspecified | Culture not determined by ancestry |
| Historical depth | Newly created; generations; millennia; geological; primordial; timeless | Numeric dates optional |
| Historical condition | Formation; continuity; flourishing; transformation; decline; catastrophe; recovery; no history | Applies to entities, regions and eras |
| Catastrophe | Absent; potential; future; current; past; recurrent; myth only | Scope and chronology required |
| Tone | Cozy; wondrous; comic; romantic; eerie; horrific; tragic; solemn; adventurous | Per view, region or era |
| Moral framing | Clear moral conflict; contested values; tragic ambiguity; plural ethics; none emphasized | Do not derive from species |
| Conflict presence | None required; optional; central | Separate from existence of risk |
| Conflict scale | Personal; community; political; existential; cosmic | Only when applicable |
| Stakes | Curiosity; belonging; craft; livelihood; justice; survival; reality | Can be low in a cosmic setting |
| Narrative focus | Exploration; domestic life; pilgrimage; romance; trade; mystery; adventure; contemplation; history | Choose several or none |
| Narrative structure | Vignette; chronicle; quest; episodic travel; saga; nested tale; atlas; ethnography; nonplot | Presentation / optional story |
| Mystery policy | Transparent; partial disclosure; disputed; hidden canon; author-undetermined; unknowable | Different states of knowledge |
| Aesthetic | Pastoral; baroque; ruinous; monumental; whimsical; austere; organic; eclectic | Visual/literary expression, not fixed consequences |
| Thematic emphasis | Memory; freedom; belonging; mortality; wonder; stewardship; ambition; identity; transformation | Authorial, may become diegetic only explicitly |

**Controls must distinguish:** `absent` (forbidden or nonexistent in the stated scope), `unspecified` (may be filled), `not applicable` (wrong kind of question), `unknown to inhabitants` (epistemic state), and `undetermined by author` (no canon answer). They are not null-value synonyms. For instance, a nonphysical god's food consumption is not zero if the entire biological concept is inapplicable. A world with no gods is different from one where the user's composer has not chosen yet.

### 18.3 Narrative families as soft profiles

Profiles suggest relationships among axes; they do not force exact characteristics. They should have inspectable preferences, not hidden rules that quietly insert war into cozy fantasy or make all elves immortal.

| Family | Typical emphases | What must remain possible |
|---|---|---|
| Mythic epic | Origins, divine genealogy, oaths, cosmic transformation | Peaceful creation, domestic gods |
| Heroic sword and sorcery | Extraordinary encounters, travel, personal initiative | Small-scale stakes, noncombat protagonists |
| Courtly romance | Vows, hospitality, courtly institutions, marvels | Failed vows, unusual social arrangements |
| Folktale / fairy tale | Taboo, gift, exchange, transformation, repetition | Unexplained wonder, nonhuman perspectives |
| Tolkienesque secondary-world epic | Deep time, language, myth and inherited landscape | Flourishing ages, no central evil |
| Dark fantasy | Unease, loss, corruption, dread | Beauty, recovery, daily routine |
| Gothic | Ancestral places, secrecy, haunting, memory | Nonviolent revelations and unresolved origins |
| Weird / cosmic | Alien ontology, enormous scale, unfamiliar motives | Benign incomprehensibility, no extinction |
| Planar adventure | Boundaries, gateways, diverse ontologies | Inaccessible realms and one-way crossings |
| Ecological fantasy | Species and habitats, symbiosis, environmental wonder | Ecosystems without universal biological rules |
| Anthropomorphic fantasy | Animal bodies, humanlike social forms, hospitality | Nonhuman senses, varied cultural roles |
| Cozy / domestic | Routine, care, community, belonging | Immense cosmic world beyond local concern |
| Industrial / arcane | Craft, manufacture, institutions, access to capabilities | Magical and nonmagical coexistence |
| Post-catastrophic | Inheritance, survival, repurposing, recovery | Recovered societies, flourishing without recurring crises |
| Political / social | Legitimacy, power, negotiation, contested institutions | Cooperation, reform without war |
| Science fantasy | Extraordinary technology, uncertain categories, ancient knowledge | Literal supernatural phenomena, no compulsory rationalization |
| Satirical | Institutional contradictions, inversion, humor | Sincere communities and serious local experiences |
| Ethnographic / exploratory | Customs, languages, artifacts, travel, perspectives | An atlas with no hero or plot |
| Metaphysical | Identity, death, causality, nature of reality | Everyday calm alongside abstraction |
| Romantic / relational | Attachment, changing relationships, commitments | Cosmic settings without universal romantic framing |
| Portal fantasy | Crossing boundaries and changed perspective | No return, accidental portals, familiar worlds |
| Wuxia-like / mythic martial (cross-cultural influence) | Mastery, schools, vows, extraordinary capability | Noncombat mastery and culturally specific treatment; not a Western default |

The profiles deliberately use broad analytic labels rather than marketing genres with exclusive definitions. Earlier studies of Redwall, Tolkien, Warhammer, Skyrim, Diablo, the Souls games, Discworld and contemporary media remain reference cases. A specific named setting is never a default profile that reproduces its lore. Source-inspired content should abstract mechanisms and generate original names, relationships, cosmologies and histories.

### 18.4 Facets, hierarchies and combination coverage

A general type can have narrower types (realm > spiritual realm > ancestor realm), but a node may need several independent facets. A subterranean domain can also be a dream realm and a living entity. A city may be a society, a place and a person in different senses; do not force these into a mutually exclusive taxonomy. Permit typed aspects and composed identities with declared links. Prefer inheritance of defaults rather than compulsory inheritance of every property.

If only twenty of the forty-plus axes had four choices each, the naive cross product would already be 4^20 = 1,099,511,627,776 combinations. That arithmetic illustrates why authoring one entry per combination is impractical; it is not a claim about actual reachable worlds. Conditional applicability, multiselects, local variations and new user-created axes change the space further. Build a compositional library whose coverage can expand instead of promising an exhaustive catalog.

**Phase 18 conclusion:** distinguish genre profile, world law, entity property, historical condition, presentation and authoring mode. Treat independent dimensions and scoped variants as the composer's vocabulary.

## Phase 19 — Mythological and narrative entity classification

### 19.1 Entities are defined by identity, not by biological species

Hesiod's Theogony presents a creation account in which primordial cosmic elements and divine beings are genealogically related [N5]. In fantasy design this suggests that a place, substance, force and person may be closely connected or different aspects of one thing. The inference is not that every cosmology should imitate Greek mythology. It is that an ontology must permit categories our ordinary classification of human settlements would rule out.

| Entity family | Subtypes / possibilities | Required questions |
|---|---|---|
| Realm | Material, elemental, spiritual, conceptual, pocket, infinite, artificial | What sort of reality? What is established about its boundaries? |
| Location | Region, landmark, surface, interior, crossing, moving place | Which realm(s)? How is it identified? |
| Structure | Constructed, living, manifested, inherited, impossible, mobile | What can be observed? Origin may be open |
| Being | Mortal, immortal, divine, animal, constructed, spectral, conceptual, distributed | Identity, applicable capabilities and relations |
| Population/species | Biological lineage, created kind, nonbiological kind | Variation, persistence, optional reproduction; no inherent culture |
| Collective | Household, polity, guild, species association, court, network | Membership, decisions, historical continuity |
| Object | Tool, artifact, relic, organism-object, conceptual object | Identity, properties, ownership/use if applicable |
| Substance/force | Material, element, magical medium, abstract influence | Scope, interactions, optional laws |
| Concept | Death, dawn, names, memory, direction, hospitality | Is it an abstract idea, an operative law or a being? |
| Phenomenon | Cycle, weather, miracle, anomaly, portal, changing condition | When/where it manifests; stable observations |
| Event | Creation, change, encounter, discovery, loss, continuity | Participants, time/scope, before/after commitments |
| Institution/practice | Ritual, archive, profession, law, festival, contract | Participation, meaning, transmission |
| Account/evidence | Myth, text, witness, artifact trace, song, disputed map | Claimant, observation, provenance and truth status |
| Narrative construct | Motif, premise, theme, viewpoint, possible story | Authoring metadata, not automatically a fictional entity |

An entity can have multiple roles and aspects. A city that is alive might possess a spatial aspect, a collective of citizens and a conscious aspect. Specify whether those are one identity or linked identities. The city may not control its citizens; citizenship does not imply an individual's body is part of its consciousness. Explicit distinctions prevent a general relation such as `located_in` from causing unwanted inferences about identity.

### 19.2 A capability vector, not a power ranking

High fantasy often uses asymmetry. A creature that can destroy a moon may be unable to understand a human joke; a mortal may be able to enter a sacred doorway that a god cannot or simply chooses not to use. Power can be incomparable without hidden balancing. The creator of Dinotopia describes deliberately retaining dinosaur appearances while imagining sapience and diverse communication abilities [N6]. The design lesson extends to fantastical beings: start from an extraordinary identity or capability, then develop only the consequences relevant to the work.

| Field | Example | Do not infer |
|---|---|---|
| Capability and scope | Can move physical mountains in its home realm | Can do everything elsewhere |
| Scale and precision | Can affect a whole coast, cannot distinguish grains of sand | Universal control over all nearby events |
| Motivation | Studies the recurrence of songs | Wants conquest or worship |
| Attention | Notices only events connected to certain sounds | Constant monitoring of mortals |
| Participation | Occasionally responds to a visitor | Always active or hostile |
| Temporal experience | One subjective day per century elsewhere | Biological lifespan or common chronology |
| Manifestation | Appears as a shadow without physical body | Food, shelter or reproductive needs |
| Limits | Unknown; or can only alter its own realm | Must have combat weakness |
| Relations | Has never encountered a nearby people | Enmity or friendship |
| Effect of proximity | None established; or localized tides | Automatic ecosystem collapse |

Capability does not imply action. But indifference alone cannot explain harmless proximity when a premise explicitly says an entity involuntarily destroys everything nearby. In that case the relevant premise must be honored: locate it beyond the affected region, describe a genuine interface or protective condition if appropriate, establish a transformed environment, or expose a contradiction if the author has locked incompatible facts. Avoid inventing a prison merely because an entity is strong.

### 19.3 Deity and religion as separate records

| Question | Alternative states |
|---|---|
| Does the entity exist? | Established, nonexistent, undetermined |
| What is it? | Person, principle, office, collective, manifestation, unknown |
| What is its relation to reality? | Created it, governs aspect, inhabits, observes, embodies, unrelated |
| How do people know it? | Direct encounters, traditions, inference, contested reports, no knowledge |
| What does it do? | Acts, refrains, sleeps, changes, communicates, no agency |
| Does it have worshippers? | None, few, cults, institutions, widespread traditions |
| Are beliefs accurate? | Supported, partially supported, false, inaccessible, unresolved |

A deity can be dead yet have a living religious institution, a real deity can lack any followers, and different gods can have overlapping domains. Glorantha explicitly links divine powers, mythic reality and everyday magic [N7]. That is one coherent profile, not a requirement for the engine. A nonreligious cosmology should be equally easy to author. A plane of death might have no ruler; a deity of the sea need not physically reside in it.

### 19.4 Structures as spectacle with or without biographies

For a giant bridge, palace or underground hall, distinguish physical observation, narrative origin, present condition, access and possible significance. Origin patterns include ordinary construction, ancient engineering, supernatural creation, growth, translocation, metamorphosis, naturally arising impossible geometry, and deliberately unknown origin. A tower may have no purpose, or its purpose may belong to a vanished being that did not share mortal concepts of architecture. Neither is an error. Offer detailed construction history only when useful and permitted by the premise.

A single structure can support different experiences: a landmark seen by travelers, a seasonal place of celebration, an archaeological mystery, a beautiful object with no practical use, or a working building with human maintenance. Separate these from its objective creation. A landmark that is only visible in a particular dream is not a physical construction project.

**Phase 19 conclusion:** entity definitions must support optional needs, multi-aspect identity, independent capability and motive, diverse existence modes and open origins. Every field should be justified by an applicable question, not filled because a database expects a value.

## Phase 20 — Narrative relationship grammar

### 20.1 The difference between a graph and a grammar

The research graph developed in early phases catalogues works, concepts and proposed relationships. A world graph records facts and possibilities within one generated setting. A grammar specifies how a valid arrangement can be extended, rewritten or composed. A graph edge saying that a work exemplifies an ancient ruin does not generate a usable ruin. A reusable pattern must specify the roles it can bind, the conditions under which it applies, the facts it adds, and what it leaves open.

Procedural-content-generation literature distinguishes grammar-based, planning, constraint-based and mixed-initiative approaches [N8]. Tracery illustrates author-facing symbolic rewriting for generative text [N9]. A narrative-world grammar needs additional persistence and semantic checking: it is not sufficient to expand a symbol into an attractive sentence and forget the entities it introduced. Wildermyth's documented event selection uses context and character roles [N10]; the transferable lesson is to make patterns conditional on relevant existing participants and circumstances, without importing its combat-centered scenario structure.

### 20.2 Relationship families and semantics

| Family | Example predicates | Scope and inference cautions |
|---|---|---|
| Ontological | embodies, manifests_as, instance_of, aspect_of | Identity, role and type are different; not all embodiment is identity |
| Spatial/topological | located_in, contains, borders, overlaps, opens_into, traverses | Direction, access, time; containment may not imply physical size |
| Genesis | created, emerged_from, descended_from, transformed_from | Origin differs from current ownership or allegiance |
| Temporal | precedes, follows, coincides, recurs, observed_before | Distinguish true chronology from witness sequence |
| Causal | enables, causes, constrains, prevents, sustains | Causal claims need applicable premises; no generic transitivity |
| Capability | can_affect, immune_to, manifests_in, requires | Permission and actual effect separate |
| Agency | desires, intends, refuses, attends_to, ignores | Actor perspective; may change over time |
| Social | belongs_to, cares_for, trades_with, governs, cooperates_with, opposes | No automatic symmetry except where defined |
| Institutional | owns, licenses, teaches, maintains, inherits, protects | Access separate from ownership |
| Metaphysical | anchors, reflects, binds, translates_identity, changes_law | Declared realm and mode; no default global propagation |
| Historical | rebuilt, discovered, abandoned, remembers, survived | Requires appropriate intervals and events |
| Epistemic | claims, believes, observed, contradicts, interprets, suspects | Claimant and evidence; no automatic conversion into fact |
| Thematic | echoes, contrasts_with, symbolizes | Usually authoring or interpretation, not cause |
| Presentation | revealed_by, narrated_by, focalized_through | Audience knowledge separate from canon |

No inference rule should be assumed merely because a relation has an appealing English name. `A contains B` and `B contains C` may be transitive in ordinary geometry, but if B is a threshold into a different realm the relationship is better represented by an explicit gateway. `A created B` and `B created C` do not make A the direct creator of C. `A believes B is a god` does not establish B's divinity. `A opposes B` does not necessarily imply B is aware of A. `A remembers B` can be mistaken. Define semantics per relation, include interval and domain, and reject inference shortcuts that create false canon.

### 20.3 Pattern contract

A proposed declarative pattern contains a stable ID and version, an author-readable description, typed roles, scope, hard prerequisites, preferences, optional bindings, effect statements, exclusions, mystery policy, and provenance. It also declares expansion budget and failure behavior. An event pattern differs from a decorative motif because it changes state or creates claims; an origin pattern differs from both because it supplies a compatible earlier relation. Example (illustrative YAML, not a decided storage format or executable code):

```yaml
pattern: threshold.seasonal_encounter
version: 1
roles:
  threshold: gateway
  origin: realm
  destination: realm
  witness: agent_optional
preconditions:
  - threshold connects origin to destination during an established window
  - no locked statement forbids an encounter in this window
effects:
  - propose an encounter event with time and participants
  - optionally propose a witness account distinct from event facts
preferences:
  - explore unfamiliar environments
  - allow peaceful observation or exchange
leaves_open:
  - gateway ultimate origin
  - future visits
  - consequences beyond affected participants
budget: one event, at most one new witness
on_failure: choose another existing window or report no eligible binding
```

The contract should not require a visitor. An opening without a witness can be an event in canon; an account can remain absent. If the source plane has no agents, the pattern might still apply to a natural phenomenon crossing the threshold, or a different pattern may be chosen. No mandatory threat or adventure reward.

### 20.4 Initial pattern library

| Pattern | Required roles / premise | Optional expansion and anti-assumption |
|---|---|---|
| Primordial emergence | entity, prior state or open origin | birth, creation or spontaneous existence; no mandatory creator |
| World made from being | realm, source being | death or transformation only if specified; body may be metaphorical or literal |
| Divine genealogy | parent/source, new entity | lineage or metaphysical derivation; no universal human reproduction |
| Vast indifferent presence | powerful being, relevant locale | observation, avoidance, admiration, no encounter; no rival required |
| Impossible landmark | location, extraordinary property | cultural response or no response; unknown construction allowed |
| Living architecture | structure, living aspect | occupants, needs or autonomy only if applicable |
| Passage opens | gateway, domains, condition | travel, exchange, discovery, no visitor; direction matters |
| Gift from elsewhere | source, recipient, object/capability | debt or gratitude optional; no automatic bargain |
| Inherited stewardship | object/place, predecessor, successor | teaching, preservation, ceremony; not all inheritance is property |
| Lost technique | capability, prior custodian, later state | partial retention, substitute method, rediscovery; no global regression |
| Ritual recurrence | practice, community or being, interval | meaning changes, divergent versions; may be a law or belief |
| Mythic transformation | entity, prior and later form | persistence or replacement declared; no compulsory punishment |
| Divergent testimony | event/subject, multiple accounts | consistent, partially compatible or contradictory claims; no automatic resolution |
| Peaceful first contact | groups, opportunity | mutual curiosity, misunderstanding, trade, no contact after; no compulsory war |
| Sacred geography | place, interpreting group | worship, prohibition, pilgrimage, art; interpretation is not canon cause |
| Wonder without explanation | observed phenomenon | consequences or merely experience; origin explicitly open |
| Institution evolves | collective, prior role, later role | continuity, name persistence, changed beliefs; no need for collapse |
| Flourishing continuity | community or realm, interval | ordinary achievements, stable landscape; history need not have catastrophe |
| Local rupture | affected domain, change event | migration, loss, repair or indifference elsewhere; scope matters |
| Cyclical renewal | phenomenon, recurrence rule | memory, variations or no persistence; not necessarily apocalypse |
| Relic reinterpreted | artifact, group, account | new use, new meaning, disagreement; no true explanation needed |
| Unvisited horizon | realm or landmark, accessibility state | existence established or disputed; do not force exploration |
| Cross-scale encounter | entities with different scale | asymmetrical attention, fleeting interaction, symbolic gift; no combat balance |
| Ordinary life in wonder | inhabitant, practice, extraordinary environment | meal, craft, companionship, observation; no epic stakes |

These are not finished exhaustive content tables. Each family can be specialized and nested. An impossible landmark can also be a living structure and a threshold, but the author must be able to choose just one aspect. A generator that combines every eligible pattern will overconnect the world. Prefer a few meaningful relations over a dense graph without narrative consequence.

### 20.5 Authoring, canon and rollback

A proposed expansion should first be a change set. It names the facts and entities added, revised, preserved or newly left open. Validate it against the active branch, locked facts, temporal scope and declared laws; allow user review where relevant; commit atomically or discard. If a narrative planner or language model suggests a beautiful description that introduces new facts, those facts are proposals, not silently established canon. Presentation may mention only established or explicitly qualified claims; it may create new canon only through an authoring operation.

**Phase 20 conclusion:** use a semantic, bounded pattern grammar over stable world identities. Keep surface prose and semantic state distinct. Avoid treating generic relation labels as executable causal rules.

## Phase 21 — Cosmological and dimensional composition

### 21.1 The world is not necessarily a planet

The 2014 D&D Basic Rules distinguish material worlds, overlapping transitional domains, elemental regions and demiplanes with distinct rules [N11]. Magic: The Gathering's Zendikar features impossible terrain and destructive beings that originate beyond the plane [N12]. Warcraft's Shadowlands introduces an afterlife with multiple domains and its own institutions [N13]. These are different solutions to the narrative problem of representing more than ordinary geographical space. The engine must be able to express them without assuming a default Great Wheel, elemental pantheon, multiverse or cosmic war.

Create an authorable cosmological topology. A realm can be located geographically, spiritually related to another place, overlapping, nested, disconnected, intermittently accessible, or linked only through a special transformation. The fictional relationship is distinct from the drawing used to depict it. A ring diagram does not mean physical proximity, and the underworld need not lie below the ground. A place may exist in two realms at once, or its residents may experience different aspects of it.

| Topology | Description | Narrative affordances |
|---|---|---|
| Single world | One domain with local laws | Grounded and high fantasy without planes |
| Stratified | Surface, sky, deep, beyond | Vertical journeys and distinct habitats |
| Parallel | Related but separate realities | Contrasting versions, counterpart identities |
| Overlapping | Different modes of existence share locations | Haunting, spirit observation, selective visibility |
| Nested | Interiors lead to larger or independent realms | Impossible architecture, hidden worlds |
| Network | Worlds connected through directed gateways | Travel, regional isolation, trade or exchange |
| Hub-and-spoke | Special realm connects otherwise separate domains | Cosmopolitan meeting place, selective passage |
| Cyclical | Realms change or replace one another periodically | Ritual, recurrence, seasonal transformation |
| Embodied | Worlds exist within or constitute a being | Cosmic anatomy, existence beyond mortal scale |
| Conceptual | Connections depend on ideas or states of identity | Names, memory, dreams, obligations |
| Branching | Alternative histories become distinct domains | Counterfactual histories, counterpart encounters |
| Unbounded | No established edge or finite extent | Wonder, unexplored horizons |
| Disconnected | No passage or exchange known or possible | Independent narratives, inaccessible entities |

Combinations are valid. A cosmology might contain three material planes, each with its own overlapping spirit domains, while an infinite conceptual ocean intersects only one gateway. A realm can be entirely uninhabited. Some realms may lack geography or ordinary spacetime; represent their adjacency in terms of accessible states rather than Euclidean distances.

### 21.2 Realm contract

A realm definition should declare only relevant properties. Examples include spatial organization, time model, matter, energy, gravity, life and death, memory, identity, causality, magic, perception and the existence of an outside. Each property can be established, locally inherited, overridden, unknown or inapplicable. Specify which default rules are inherited from a broader context; do not assume material-world biology unless the author has chosen it. A realm with no notion of death is different from one where everybody is immortal: mortality may be a category error rather than an infinite lifespan.

| Property | Material realm | Conceptual realm example |
|---|---|---|
| Space | Physical distance | Adjacency by similarity of memories |
| Time | Calendar years | Change occurs only when something is remembered |
| Inhabitants | Biological organisms and other beings | Names that persist independently of speakers |
| Death | Biological cessation | Loss of referent, transformation or inapplicable |
| Travel | Movement through terrain | Reclassification, remembrance or an explicit gateway |
| Resources | Food, materials, energy | None assumed; possibly attention or identity if specified |
| Governance | Institutions may emerge | May have no institutions or unfamiliar forms |
| Evidence | Physical traces | Persistent echoes, records in another realm |

Do not make all concepts interchangeable metaphors. A plane of memory can be a literal fictional domain while a character's remembered world is an epistemic representation, not necessarily a plane. Similarly, an author's alternative draft is not automatically an in-world parallel timeline. Use different object kinds for realms, accounts and authoring branches.

### 21.3 Boundary/interface contracts

The important technical question is not whether every realm uses the same laws. It is how effects cross boundaries. A gateway record should specify the source and destination, direction, conditions of entry, possible costs if established, applicable forms of travelers, transformation on crossing, time mapping, whether information or influence can pass without a traveler, and persistence of imported effects. Any field may be intentionally unknown when appropriate.

A fire elemental visiting a human village might retain its form, acquire a material body, appear only as light, be unable to enter, or be perceived by one resident. These options change the narrative without requiring the plane of origin to become conventional. A portal into a world without time need not admit a moving physical body at all. A prayer may transmit meaning across a boundary that does not permit physical travel.

Example: a gateway beneath a mountain opens into a subterranean realm whose size exceeds the mountain's volume. Established observation: travelers leave a marked entrance and arrive in a landscape with its own horizon. No origin explanation is established. The physical volume of the mountain is irrelevant to the realm's interior unless a separate property couples them. The real consistency obligation is that travel, visibility and any known return conditions remain compatible with the premise.

### 21.4 Temporal correspondence and causal boundaries

Do not require every realm to share a world year. Use a local calendar or a partial order. When two realms interact, specify correspondence only where needed: one crossing can map an origin event to a destination event, and later crossings can establish further relationships. A realm may experience one interval between two crossings while another experiences a much longer interval. A being may be present in one realm before a crossing and absent after it without defining a global clock.

Distinguish causal dependence, chronological precedence and ordering of disclosure. If a portal permits backward travel, the engine needs an explicit policy: fixed history (events already include the visit), branching history, mutable history with revision and consequences, or unresolved paradox deliberately accepted as a premise. None should be the default for ordinary history. A temporal cycle may be valid under a recurrence law without allowing every event to cause itself. A contradiction in dates can still be a mistake if no applicable time rule permits it.

### 21.5 Cosmic hierarchy without mandatory opposition

A cosmology can contain creator entities, caretakers, local powers, unconcerned ancient beings, ordinary residents and non-agent phenomena. Hierarchy is one relationship among many. A god of a realm need not have created it; a creator need not rule it. A domain can exist without a deity. A cosmic being may not occupy a place in any hierarchy recognizable to mortals. The engine should represent authority, capability, existence scale, knowledge and participation independently. Cosmic order may be a law or an interpretation; cosmic struggle may be central or absent.

### 21.6 Worked cosmological design: The Three Margins

The material domain is a disk of inhabited coasts and uninhabited inland seas. Above it is a chain of suspended islands accessible through seasonal bridges of light. Beneath some caverns are thresholds into a realm with no finite exterior volume. Both are established observations, not a construction puzzle. The third margin is a realm where unspoken promises persist as landscapes; a visitor reaches it by taking on an identity associated with a promise. It is not an afterlife, although one coastal religion believes it is. An enormous being inhabits the lower realm, possesses power to alter its geography, and is uninterested in the coasts. The upper islands have ordinary agriculture in some settlements; their material history may be elaborated by an external generator if requested. The promise realm has no assumed metabolism, households or economy. The three margins need not have a common origin. No threat is pending. This is a qualitative demonstration of distinct realm contracts, not an executed generation result.

**Phase 21 conclusion:** represent cosmology as a graph of heterogeneous domains and explicit interactions. Avoid both compulsory natural explanation and indiscriminate magic that silently breaks established facts.

## Phase 22 — Mythic history, extraordinary events and historical depth

### 22.1 History as a set of commitments, not a calendar simulation

The earlier research proposed thousands of years of historical depth and detailed material development. That remains available, but the narrative engine should not confuse historical depth with the number of years or events represented. A timeless realm can be ancient in narrative significance without possessing a chronology. A 2,000-year kingdom can have eight defining events and long periods of quiet continuity. A world may be newly created with inherited memories if that is an established premise. Mythic history can be organized by changes of state, named eras, divine succession, recurring events or the sequence in which beings became capable of certain actions.

Hesiod's Theogony provides an example of cosmogony and divine succession as a narrative structure [N5]. Elden Ring's official history ties the destruction of an extraordinary object to a breakdown of the established world order [N14]. Lorwyn and Shadowmoor provide an example of dramatic periodic transformations of a plane and its inhabitants [N15]. These suggest different classes of historical event; none is a universal trajectory. A world may have no shattering, no succession war and no cyclical disaster.

### 22.2 Historical pattern families

| Family | Possible events | Distinctive alternative |
|---|---|---|
| Cosmogony | Emergence of space, first light, creation of domains | Uncreated or origin unknown |
| Ontological transformation | Death becomes possible, space folds, a law changes | Stable laws for all recorded time |
| Primordial encounters | First contact between beings, discovery of a new plane | Beings remain unaware of each other |
| Mythic construction | Manifested architecture, divinely raised geography | Impossible feature with no established origin |
| Cultural formation | First teaching, new naming convention, exchange of traditions | Gradual change without singular founder |
| Flourishing | Gardens, arts, institutions, shared achievements | Persistent stability with no major event |
| Expansion | Migration, exploration, new settlements or gateways | Communities deliberately remain local |
| Institutional transformation | New forms of rule, reform, changed ritual | Multiple forms coexist |
| Revelation | Discovery of artifact, new understanding, divine encounter | Ambiguous evidence; discovery only for some observers |
| Loss | Disappearance of language, capability or being | Loss without catastrophe or violence |
| Rupture | Realm separation, failed magic, local disaster | Repair, adaptation, nonaffected regions |
| Renewal | Return, rebirth, reconstruction, reinterpretation | New form without restoration of original order |
| Recurrence | Seasonal crossing, repeating cosmic transformation | One-time event, unpredictable recurrence |
| Quiet persistence | Continued habitation, stewardship, stable relations | Change in meaning without material change |
| Termination | Realm ends, species ceases, cosmology transforms | Not mandatory; no follow-on era required |

An event record should specify participants (possibly none), affected domain, applicable ordering, facts before and after, relations created or ended, evidence if established, and open questions. Events do not need agents: an unexplained manifestation may occur. Conversely, an agent's actions should be intelligible within its own motives when motivation is established. Research in narrative planning treats character intentionality and causal soundness as distinct requirements [N16]. Use that insight where characters are involved; do not impose human intention on a non-agent phenomenon or a god whose motives are intentionally inaccessible.

### 22.3 Event-first retrospective generation

Given a desired present, choose significant historical anchors and build dependencies backward. Consider an old celestial harbor where ships no longer land:

- Present fact: ships once used the harbor, but no arrivals have been observed for a century.
- Possible predecessor: crossings gradually became rare, or visitors ceased choosing that route, or a realm changed.
- Optional origin: a previous people constructed the harbor, the platform appeared naturally, or its origin remains unknown.
- Optional intervening history: a community repurposed it as a garden; a song preserves an account of departure.

The absence of arrivals does not prove the gateway closed. If the world already has established evidence of a recent arrival, the first statement cannot be globally true; it might be a local witness's belief. Retrospective authoring is powerful because it builds coherent significance around chosen features, but it requires state checking and explicit epistemic scope to avoid confabulation. Do not fill all gaps simply because a predecessor can be invented.

### 22.4 Multiple chronologies and histories of interpretation

A single event can have a true occurrence, an observed consequence, an oral tradition, an official account, a disputed scholarly theory and a later fictional adaptation. The engine must preserve all six as distinct. A god's genealogy may be an established fact in one cosmology and an in-world story in another. A user who wants multiple creation myths should not be forced to choose the objective true one. An author-undetermined origin can still have reliable established observations about what exists now.

Example: an aerial stair appears every hundred local years. The earliest surviving coastal record describes a visit during the fourth opening known to its author. It is not necessarily the fourth opening in the world's existence. A later calendar may number that event as year one. Another community may have no record. A traveler returning from the stair might have experienced a different local interval. All facts can coexist without assuming a single omniscient chronology.

### 22.5 Catastrophe, scale and persistence

Prior review identified the misclassification of future catastrophes as current in the old prototype; this narrative specification does not repair it. Instead, define present condition relative to an explicit reference context. A future threat is not a present crisis. A catastrophe may be local, planetary, planar or cosmological, and may affect only particular laws, species or relationships. It does not automatically destroy all social institutions or all knowledge. A crisis narrative may be generated as an optional episode while the broader world remains stable.

When authors request a cosmic extinction event, do not weaken it merely to preserve a default city. If a law truly eliminates every mortal in its scope, a surviving ordinary mortal requires a declared exception, an unaffected domain, a revised premise or an explicitly alternate branch. If the author wants a world with no survivors, that is valid. Equally, when no catastrophe is requested, do not introduce one as a shortcut to historical depth.

### 22.6 Three qualitative history structures

| World | Early condition | Subsequent anchors | Present state |
|---|---|---|---|
| Garden of the Second Horizon | Ancient sky gardens exist; no known creator | Migration of flying beings; establishment of hospitality customs; several generations of garden stewardship | Peaceful exploration, no war or looming disaster |
| The Unfinished Sea | A material world exists alongside a realm of unfinished things | A divine being relinquishes a domain; an ocean becomes traversable through special names; several settlements reinterpret the change | Ordinary coastal life beside a metaphysical mystery |
| The Atlas of Empty Palaces | Vast structures predate current reality or their origin is open | Passage of nonhuman travelers; discovery by later inhabitants; reuse of selected places; closure of one gateway | Inhabited regions, unvisited complexes and conflicting accounts |

These are authored examples, not outcomes of a historical simulation. None needs to supply a precise date for every event. In a grounded region, the user can ask the existing generator for chronological and material elaboration after the narrative anchors have been established.

**Phase 22 conclusion:** generate history through state changes, continuity, partially ordered anchors and evidence. Support both forward and retrospective authoring; retain meaningful gaps.

## Phase 23 — Narrative combinations, contradictions and exceptions

### 23.1 Compatibility is not probability and probability is not quality

A conventional randomizer may forbid combinations rarely encountered in existing media. That would severely limit originality. A cozy fantasy world containing giant, terrifying-looking beings is not a logical contradiction. A flourishing civilization inhabiting the aftermath of a catastrophe is not contradictory. A nonreligious civilization living in a universe with real gods is possible. A magical civilization with no industry may be coherent. Genre conventions are preferences and defaults, not world laws.

Distinguish at least five cases:

| Case | Meaning | Treatment |
|---|---|---|
| Hard contradiction | Established statements cannot both hold in the same scope under declared laws | Explain and ask for a decision if both locked |
| Apparent contradiction | Statements concern different places, times, identities or accounts | Resolve scope or preserve disputed claims |
| Legitimate exception | A stated rule has a documented local override | Retain both rule and exception, delimit consequences |
| Unusual combination | Rarely co-occurring aesthetics, themes or premises | Explore without requiring a rationalization |
| Underdetermined premise | A necessary or optional fact has not been established | Propose alternatives or leave open if allowed |

Reality within a fantasy setting can be contradictory in a deliberately defined way. An object might simultaneously exist and not exist depending on observer, state or law. Do not use such a premise to infer arbitrary unrelated facts. A practical representation can treat incompatible observations as scoped propositions, with an explicit paradox policy where ordinary resolution is impossible. The system need not choose a particular formal logic now, but it must not let one contradiction invalidate every check or erase all prior commitments.

### 23.2 Constraint priorities

1. Explicit exclusions, locked canon and selected law contracts are hard within their scope unless revised by the author.
2. Derived invariants hold only when their rule prerequisites apply. A biological accounting rule is not applicable to an entity that exists as music.
3. User preferences, genre defaults and style settings are soft unless the user explicitly makes them mandatory.
4. Creative opportunities, novelty and aesthetic judgments are selection aids, not canon requirements.
5. Unspecified properties may be filled by an eligible pattern, but intentionally undetermined origins and mysteries cannot be automatically resolved.

A lock has scope: all of a world, a realm, a region, an entity or a field. An explicit prohibition on gods in one realm is not automatically a prohibition on mortals telling stories about gods. If the user forbids the existence of any divinity across the entire cosmology, the composer should not create a hidden god. If the user merely wants no divine intervention in a local story, gods may exist elsewhere. A pattern must check the exact meaning of the constraint.

### 23.3 Creative reconciliation operators

| Operator | Example | Limit |
|---|---|---|
| Localize | A dead god is absent in most realms but manifests as a landscape elsewhere | Requires scoped premise, not a silent loophole |
| Distinguish times | A city is ruined in one age and flourishing in the current age | Dates or ordering must permit both |
| Distinguish knowledge | A historian and a priest disagree about a bridge's origin | Does not change actual facts |
| Distinguish identity/aspect | A living tower has a physical and a dream aspect | Avoid inventing aspects to override locks |
| Introduce interface | Immense realm reached through a small doorway | Only if allowed by cosmological contract |
| Define conditional exception | A crossing occurs only during a named seasonal event | State its scope and effects |
| Preserve asymmetry | Powerful being has no interest in local affairs | Does not negate involuntary effects already established |
| Leave mystery | Tower's maker remains undetermined | Not a fix for two incompatible established facts |
| Branch | Two alternate histories are kept separately | Alternate draft is not automatically canon |
| Request author decision | Both conflicting facts are locked | Never silently choose one to discard |

The goal is to reconcile only where useful. Many unusual pairs need no reconciliation at all. A gigantic creature in a gentle story does not require an explanatory paragraph about why the story is gentle; the creature may simply be part of the landscape. The old research emphasized causes and consequences. The new engine should add the principle that mere coexistence is often meaningful enough.

### 23.4 Combination laboratory (qualitative, not simulated)

The following handcrafted combinations exercise the proposed grammar. They are counterexamples to restrictive genre assumptions, not statistically sampled output. Each setting is original and deliberately concise.

| Combination | Distinctive world design | What the engine must avoid |
|---|---|---|
| Cozy + cosmic + dead gods + industrial magic | Communities illuminate caverns using gentle light from ancient divine remains; enormous indifferent beings pass far below | Making remains evil or requiring an awakening |
| Heroic + no gods + planar travel + low magic | Rare gates lead to distant mundane worlds; travelers achieve remarkable feats without divine assistance | Adding deities to explain gates |
| Horror + flourishing + beautiful architecture | A prosperous city has an unexplained district where voices remember people who have never existed | Treating prosperity as proof horror is impossible |
| Epic + no central conflict + thousands of years | An atlas of civilizations exchanging songs across slowly moving islands | Inventing a world war to justify epic scale |
| Anthropomorphic + alien ontology | Sapient animal forms inhabit dream landscapes and ordinary coasts, with distinct rules of identity | Assigning uniform cultures or human diets to all beings |
| Low accessible magic + enormous supernatural power | Mortals cannot practice magic, but remote entities alter distant constellations | Equating low access with low mythic magnitude |
| High technology + literal magic + uncertain religion | Workshops manufacture complex devices and use established ritual phenomena; gods remain unconfirmed | Explaining every miracle as forgotten science |
| Ancient catastrophe + stable present + local comedy | Old infrastructure becomes a backdrop to peaceful craft rivalry and community stories | Treating recovery as temporary prelude to another apocalypse |
| Timeless realm + dated mortal history | An eternal archive is connected to successive mortal generations by individual crossings | Requiring a global calendar |
| Empty world + exquisite spectacle | Vast living architecture and unvisited oceans exist without a single civilization | Generating a default human population |
| Powerful monsters + no moral alignment system | Great beings pursue independent activities; encounters depend on circumstance and individual action | Universal hostility, combat tiers or ancestry-based morality |
| No conventional geography + religious narrative | A collection of places connected by promises and memories; beliefs differ about their origin | Forcing a terrain map or biological resource economy |

### 23.5 Deepen, do not merely decorate

Combine premises so they influence selected relationships rather than simply adding adjectives. A floating city is mechanically different from a grounded city only if the selected view actually needs travel, accessibility or weather; it is aesthetically distinct even if not exploited. A spiritual realm may change how people understand death, or it may be entirely unknown to them. A narrative composer should propose meaningful connections, but the author can choose not to connect a feature. Distinctiveness is not proportional to graph density, number of factions or amount of suffering.

A strong test is the name-removal test: if two worlds become indistinguishable after proper names are removed, their variation may be superficial. Another is the local experience test: can two inhabitants experience the same extraordinary place differently without contradicting established facts? A third is the absence test: can we remove war, human beings, gods or conventional physics and still produce a complete world for the requested scope?

**Phase 23 conclusion:** unusual combinations are valid by default. Repair real conflicts with scope, explicit exceptions or authorial decisions. Never make compatibility synonymous with resemblance to established media.

## Phase 24 — Randomization, configuration and variation

### 24.1 One composer, multiple modes

Mixed-initiative generation studies describe human and procedural systems collaborating on creative content [N8, N17]. For this project, manual authoring and randomization are not separate products. Both should operate over the same typed premises and world graph. A user-authored premise must be usable by the generator just as a procedurally suggested premise is editable by the user.

| Mode | User control | System behavior |
|---|---|---|
| Manual | Sets all requested properties | Validates, offers optional expansions, does not fill unrequested details |
| Guided | Gives premise or desired genre blend | Suggests coherent options and asks only about actual conflicts or needed choices |
| Partial random | Locks selected facts | Samples only eligible unspecified or explicitly rerollable fields |
| Weighted random | Assigns preferences or profile mixture | Biases candidate selection without turning preferences into prohibitions |
| Full random | Gives broad scope or no starting facts | Samples across available ontology and patterns; does not default to mundane history |
| Variation | Selects a previous world and preserved facts | Creates a branch and changes designated unlocked aspects |
| Experimental | Requests unusual combinations or anti-cliché | Favors underrepresented combinations while honoring hard constraints |
| Expansion | Selects an existing entity, era or region | Extends local graph, preserves unrelated canon |
| Refinement | Requests greater specificity in selected area | Adds detail without requiring a new cosmology or new world |

### 24.2 Configuration semantics and locks

A control needs more than a dropdown. Record its value, scope, constraint strength, provenance and whether it can be randomized. Suggested authoring states are unspecified, fixed, weighted, excluded and deliberately open. For example:

```yaml
world:
  composition_mode: partial_random
  scope: three realms, selected historic landmarks
  locks:
    - mortal_accessible_magic: rare
    - cosmic_power_magnitude: unbounded_by_known_rules
    - primary_tone: cozy
    - active_extinction_crisis: absent
  preferences:
    - impossible_architecture: high
    - peaceful_exchange: high
    - divine_existence: unspecified
  open_mysteries:
    - origin_of_the_largest_structure
  optional_detail:
    civilization_generator: disabled
```

This is an illustrative configuration, not a final API or a choice of YAML for implementation. A tone lock constrains requested presentation, not every historical event. `active_extinction_crisis: absent` does not necessarily prohibit old local catastrophes; a broader exclusion can be specified if desired. A reroll cannot fill the largest structure's intentionally open origin. A request to expand architecture cannot implicitly reroll divinity. Provide a visible summary of all locks and exclusions before generation.

### 24.3 Randomization as constrained composition

A proposed conceptual workflow is:

- Interpret explicit premises, requested scope and selected output types. Separate hard constraints from preferences and open questions.
- Choose the most consequential unbound premises first, guided by current graph context rather than a universal fixed axis order. If the user starts with a character, that character may anchor the process.
- Retrieve eligible patterns whose prerequisites match the chosen scope and existing entities. Include an option to create no additional relation when allowed.
- Sample or choose candidates using declared preferences, novelty and local context. Reject only candidates that violate actual constraints; report reasons when useful.
- Expand a bounded set of entities, relationships, historic anchors and optional experiences. Reuse existing entities when meaningful, but do not force all lore into a single connected myth.
- Validate proposed facts, surface genuine conflicts, and distinguish unresolved mysteries from incomplete output. Preserve accepted canon and stop at the requested scope.
- Present a world brief or other requested view derived from accepted graph records; allow the user to lock, edit, reroll or branch selected portions.

This is a constructive generation procedure, not a historical simulation. Some grammars may be deterministic, some random and some human-authored. A planning system may be useful for selected stories with explicit goals; it should not be required to generate a world with no plot.

### 24.4 Weighting, diversity and randomness

Uniform sampling of all individual options will not necessarily produce a useful distribution of whole settings. If there are twenty motifs about war and one about communal gardening, selecting uniformly among motifs biases the experience toward conflict. If a rare candidate has many possible expansions, it may dominate the output indirectly. We should design hierarchy-aware and context-aware weights, allow user-controlled preferences and audit realized content when implementation begins. An absence option needs deliberate support; an explicit zero probability should mean excluded for that generation scope, not simply uncommon.

Suggested design controls: familiar versus unusual; sparse versus dense extraordinary features; local versus cosmic focus; connected versus independent mythology; gentle versus threatening presentation; known versus unexplained phenomena; degree of detail; amount of historical change. Avoid a single slider for creativity or realism. Every control should have a clear semantic effect and should not cause unrelated axes to change without reason.

For reproducibility, persist a seed if a random algorithm supports one, the pattern-library version, settings, locked facts, choices and resulting graph. A seed alone may not reproduce outputs after content changes or calls to nondeterministic external models. Save accepted canonical output as the authority. Regeneration should not silently replace it.

### 24.5 Local variation and authorial continuity

When rerolling a realm's atmosphere, consider which relationships depend on the changed premise. A realm with no physical form may still contain a structure that is a concept; a conventional city description might need revision. Show affected dependent facts, preserved facts and alternatives. Do not automatically regenerate unrelated regions. When a locked fact becomes inconsistent with a requested edit, explain the conflict. A branch can hold a what-if variant without rewriting the original.

Dependency information must distinguish causal dependence, semantic reference and thematic association. If a god created a bridge, changing the god's name should update references but not rebuild the bridge. If the god is removed from canon, a creation event referring to it requires a decision. If the god's motives change, the bridge's existence may remain unaffected. The engine should preserve meaning, not use generic graph reachability to delete all connected facts.

### 24.6 Evaluation plan for the eventual randomizer

Smith and Whitehead's expressive-range research evaluates the diversity and distribution of generated levels instead of simply counting output volume [N18]. Apply that idea to fantasy composition when the user authorizes implementation or testing. Define separate measures of premise diversity, realm topology, presence/absence of civilization, power participation, conflict prominence, historical pattern distribution, mystery resolution and structural novelty. A high number of possible strings is not proof of meaningful expressive range.

The eventual tests should examine coverage of combinations and deliberate exclusions, not reward maximum graph density or novelty at any cost. Review examples for cultural stereotyping, repeated apocalypse patterns, forced villainy, shallow re-skinning, unexplained contradictions, and over-explanation. Human review is needed for aesthetic quality and authorial usefulness; automatic structural checks can test validity but cannot establish wonder. No such tests are executed in this research phase.

**Phase 24 conclusion:** create an author-controlled, inspectable composer with conditional sampling, stable locks, optional absence, local variation and explicit canon history. Randomization is a mode of authorship rather than a separate world model.

## Phase 25 — Consolidated candidate narrative engine specification

### 25.1 Product definition and non-goals

**Purpose:** an independent, configurable fantasy-world composition engine able to construct original worlds from any supported narrative premise, combine and vary fantasy traditions, and preserve coherent mythic histories and identities. It produces structured worlds that can support future stories, games, exploration and optional civilizational elaboration. It is not required to produce a story with a protagonist.

The phrase "universal fantasy engine" is a design ambition, not a mathematical guarantee that finite software can anticipate every human narrative. The system should permit new entity types, relationship semantics, realm laws, pattern families and configuration dimensions to be added without rebuilding the whole engine. It should not claim universality until expressive coverage and extensibility have actually been evaluated.

**Non-goals for initial scope:** continuous civilization simulation; reconstruction of an existing copyrighted setting; physically explaining every supernatural phenomenon; automatically generating a full game; exhaustive enumeration of all combinations; forced combat balance; compulsory conflict, war or extinction; mandatory city generation; dynamic population/resource simulation; choosing a final database, programming language, model provider or UI stack before the existing environment is inspected and implementation is authorized.

### 25.2 Conceptual architecture

| Component | Responsibility | Must not assume |
|---|---|---|
| Research catalog | Sources, media observations, motifs, comparisons, uncertainties | Research assertions are executable rules |
| Composition library | Typed entity definitions, profiles, premises, relationship semantics, reusable patterns | Every pattern is applicable in every world |
| Composer | Author constraints, configuration, sampling, expansion, variation | All missing facts must be filled |
| Canon/world model | Accepted identities, scoped facts, events, observations, claims, mysteries | All realms obey one law set |
| Validation and revision | Check applicable invariants, explain conflicts, apply bounded changes, preserve versions | Earth realism is the universal validator |
| Presentation | Atlas, mythology, timeline, entity descriptions, experiences and optional stories | Uncommitted narrative embellishment is canon |
| Optional elaborator interface | Translate selected requests into an external detail generator and review its returned proposals | The civilization generator is always installed or usable |

These are logical responsibilities, not a mandate for separate services or packages. The composer and narrative engine can share an application. The civilization generator should be callable only when requested or enabled and suitable for the selected domain. There is no assumption that the existing generator has an API, that it supports nonhumans, or that its current outputs have a particular format.

### 25.3 Proposed information model

| Record | Essential contents |
|---|---|
| World project | Stable identity, branch/revision, scope, selected defaults, configuration |
| Composition constraint | Target, scope, value, strength, source, rerollability, explicit absence policy |
| Realm | Identity, topology, declared law properties, time model, epistemic and applicability states |
| Entity | Stable identity, types/aspects, names, descriptions, applicable properties, status |
| Relation | Predicate definition, participants/roles, qualifiers, scope, interval, provenance |
| Event | Participants or non-agent phenomenon, ordering, affected scope, state changes, causal references |
| Fact assertion | Subject, predicate, object/value, scope, applicable time, canon status, provenance |
| Claim/account | Claimant, asserted content, evidence, epistemic status, audience or cultural context |
| Mystery | Subject/question, whether hidden, inaccessible, disputed or author-undetermined, resolution permissions |
| Law/exception | Applicable domains and entities, condition, effect/invariant, priority, override scope |
| Pattern | Version, roles, eligibility, effects, exclusions, preferences, expansion bounds, source inspiration |
| Change set | Additions, revisions, removals, dependencies, retained facts, validation result |
| Narrative view | Perspective, selection of canon/claims, disclosure rules, presentation objectives |
| Elaboration request | Requested region/entities, locked facts, permitted assumptions, desired output detail |

Do not overload canon status with truth status. A canon fact may establish that a witness made an incorrect claim; the existence of the claim is true, its content is not. Separate `accepted` from `proposed` and `superseded` in authoring state; separate objective facts from in-world interpretations in epistemic state. A concealed true fact may be available to the author while unavailable to a particular audience. An author-undetermined origin has no hidden answer. A fact can be globally established while local records remain incomplete.

### 25.4 Functional requirements and acceptance evidence

The following are candidate requirements for eventual approval. They convert the research into observable behaviors without committing to a technical implementation. No acceptance tests have been executed.

| ID | Proposed requirement | Acceptance demonstration |
|---|---|---|
| NAR-01 | Independent operation | Produce and reopen a complete high-fantasy world with no civilization generator installed or invoked. |
| NAR-02 | Multiple starting points | Start separately from a premise, entity, desired outcome and theme; each produces a valid world brief with persistent identities. |
| NAR-03 | Manual composition | Specify a world explicitly; system validates without automatically introducing optional gods, wars or cultures. |
| NAR-04 | Partial randomization | Lock a realm topology, magic-access level and no active apocalypse; reroll other fields without violating locks. |
| NAR-05 | Full randomization | Generate a world from the enabled library without requiring manual entry of every axis. |
| NAR-06 | Weighted preferences | A future sample-based evaluation shows the intended shift in the relevant distribution; preferences do not override hard constraints. |
| NAR-07 | Variation/branching | Preserve an accepted world and produce a variant with selected changes; unrelated canon remains intact. |
| NAR-08 | Nonexclusive taxonomy | A realm may be simultaneously subterranean, spiritual and living without duplicate identities or forced category loss. |
| NAR-09 | Explicit absence | Generate a world with no gods, no humans, or no civilization when selected; distinguish exclusions from unspecified properties. |
| NAR-10 | Extraordinary premise | Generate a floating continent and a non-Euclidean underground realm without requiring conventional engineering explanations. |
| NAR-11 | Entity applicability | Do not assign diet, reproduction or wealth to conceptual beings unless premises make those properties applicable. |
| NAR-12 | Independent power and participation | Establish a world-ending-capable entity that is indifferent and never attacks; no invented balancing antagonist or compulsory plot. |
| NAR-13 | Heterogeneous realms | Establish domains with different time, spatial and mortality rules, and express their relevant interactions. |
| NAR-14 | Boundary semantics | Preserve one-way or seasonal passage rules; do not infer universal accessibility from topological adjacency. |
| NAR-15 | History | Represent centuries, mythic ages, partial ordering and timeless domains without demanding a global timestamp. |
| NAR-16 | Crisis status | Future, active, historical, hypothetical and absent catastrophes remain distinguishable in a selected present context. |
| NAR-17 | Epistemic separation | Store mutually contradictory myths about one landmark without creating two incompatible objective origins. |
| NAR-18 | Permanent mystery | Leave an explicitly open origin unresolved through expansion and reroll operations. |
| NAR-19 | Scope-aware validation | Explain a true contradiction between locked facts; do not automatically reject a rare genre mixture. |
| NAR-20 | Explicit exception | Preserve a local magical exception without silently changing unaffected realms. |
| NAR-21 | Bounded expansion | Fulfill a limited authoring request without recursively generating ancestors, pantheons, civilizations or entire eras. |
| NAR-22 | Stable canon | Save stable identifiers, relationships and accepted facts; changing a label does not change historical events. |
| NAR-23 | Revision visibility | Preview proposed changes and their dependencies; cancel or branch without corrupting accepted canon. |
| NAR-24 | Presentation integrity | Generate multiple perspectives from the same world; do not turn embellishments or beliefs into hidden canon. |
| NAR-25 | Optional plot | Produce an atlas, mythic chronicle or tranquil setting with no central quest, antagonist or conflict. |
| NAR-26 | Optional material elaboration | Request grounded detail for a selected human settlement without forcing other realms through the same process. |
| NAR-27 | Extensible library | Add a novel entity kind, predicate and pattern without changing the meaning of existing records. |
| NAR-28 | Provenance | Distinguish source-inspired motif, author decision, generated proposal and accepted world fact. |
| NAR-29 | Meaningful expressive range | Review outputs across predefined combination cases; diversity cannot be satisfied by proper-name changes alone. |
| NAR-30 | Recovery and reproducibility | Save accepted results and relevant library/configuration versions; document any nondeterministic operations. |
| NAR-31 | No forced linkage | Independent cosmic regions and unvisited entities may remain unconnected; no demand that every entity have narrative utility. |
| NAR-32 | Narrative pluralism | Support peaceful life, contemplation, creation, discovery, horror, romance, trade and adventure as distinct optional experiences. |

### 25.5 Integration contract for an existing civilization generator

The user has stated that a realistic, historically contextual human city/civilization generator already exists. The research cannot establish its actual supported inputs, output granularity or extension points without reviewing it. Do not duplicate its work by default. A useful conceptual boundary is a bounded elaboration request:

**Input:** selected locality, time context, known inhabitants, world-law assumptions relevant to the locality, locked narrative facts, requested granularity, allowed areas of invention. For example, request a historically plausible river town of human inhabitants whose local trade history includes a gateway opening once every century. Pass the gateway as an established contextual fact rather than asking the city generator to explain how it was built.

**Output:** proposed settlement details, historical or material facts, assumptions, any conflicts with supplied conditions, and links back to relevant entity IDs. Treat these as proposed until reviewed against the narrative world. Preserve externally generated data at its appropriate granularity; avoid flattening rich local records into generic prose if the actual interface supports structured results.

**Applicability:** human and historical constraints may be inappropriate to floating landscapes, conceptual entities or nonhuman cultures. Do not pretend the existing tool can solve these domains. A high-fantasy world may use the civilization generator for one human market town, nowhere else, or not at all. If an elaborator is unavailable or rejects the premise, the narrative engine remains usable and can retain a qualitative description.

**Authority:** recommend that accepted narrative canon govern cross-domain premises. The external tool owns its own detailed output until explicitly imported or linked; the adapter proposes how that detail belongs to the selected narrative world. It cannot silently rewrite cosmology. A later architecture review should determine identity, data ownership, revision and interface contracts once the existing code is available. No decision about an actual integration protocol is made here.

### 25.6 Worked authoring case: The Country of Lanterns Below the Sky

This example brings the complete research together without simulating or importing an existing setting. It begins with an author selecting cozy wonder, extreme mythic scale, three connected realms, rare accessible magic, no active apocalypse and an intentionally unknown origin for the largest structure. Other properties are available for composition.

**Core premise:** Beneath the ordinary sky hangs an impossibly large roof of luminous stone. It is neither the roof of a city nor the shell of a known creature. It has no established maker and extends beyond every recorded journey. Some lands have normal days and nights; others are lit by patterns in the roof. Nothing about the origin is resolved. The scale is a source of beauty and curiosity rather than a problem that needs an engineering explanation.

**Cosmology:** The lower country is a material realm with forests, rivers and communities. A network of openings leads to an aerial land where the direction of falling depends on each island. A third domain is a realm of unvoiced songs. Its beings do not have bodies or consume material resources. They can be perceived near certain openings when particular melodies occur, but this is not established as a mechanism for physical travel. Its chronology is not mapped to the material realm.

**Major entities:** The roof itself is a location/structure with a known appearance, vast extent and unresolved origin. The Far Listener is a being that can shift entire islands and is interested only in very slowly changing resonances. It has no established mortal needs, does not rule a nation, and has never shown an interest in most inhabitants. A community of winged beings maintains several aerial gardens; their culture is learned, not fixed by species. Human communities on the lower rivers live alongside travelers from some of those gardens. A traditional group of song collectors preserves local accounts. No divine system is established, and there is no assumption that the Far Listener is a god.

**Relations:** The roof is visible from parts of the lower realm. The aerial gardens are connected to selected lower places through openings. The song realm can be perceived through some interactions but is not assumed physically accessible. The winged and human communities occasionally exchange knowledge and hospitality. The Far Listener inhabits a remote area and has no established social relationship with most communities. The collectors preserve claims about the roof, not facts about its maker.

**History anchors:** The roof predates the earliest surviving records. A documented gathering brought travelers from the upper islands into contact with a lower river settlement. Subsequent generations developed a festival centered on unfamiliar songs. Several generations later a route between gardens ceased to be used, although the reason remains uncertain. Today communities maintain a few long-established routes, and some paths are unvisited. No event requires war, collapse or prophecy. Time intervals can remain qualitative until the author requests a dated local chronology.

**Views:** A traveler can describe the first sight of the roof. A gardener can explain everyday routines on a particular island. An archive can present different creation stories without resolving them. A local resident can recount an uneventful festival. An optional adventure can concern a lost route or a new song, not the destruction of the world. A writer can later choose a horror narrative in a different region or era without contradicting the original setting's cozy perspective.

**Optional integration:** The user may request a detailed human river town. Its buildings, trades, households and political history could be elaborated by the existing generator if compatible with its supported scope. That is not necessary to produce the above world. It should not be applied automatically to the song realm or to the Far Listener.

**Variation:** Lock the roof, its unknown origin and the three realms. Reroll the upper inhabitants, regional architecture and narrative focus. A new branch might emphasize scholarly exploration rather than hospitality, while the Far Listener's power remains unchanged. If the user also locks the garden community, a reroll must preserve it. The variation is an authoring branch, not an in-world alternate universe unless the user makes it one.

### 25.7 Evaluation matrix and development gates

A future implementation should be evaluated in three independent ways: semantic correctness, expressive range and authoring usefulness. The earlier master review showed why internal model behavior is not validation of historical truth. Here, testing should avoid the analogous mistake of treating a valid graph as proof of compelling art.

| Gate | Required evidence | Failure implication |
|---|---|---|
| A — Representation | Hand-authored examples of ordinary, mythic, conceptual and heterogeneous worlds can be stored without forced fields | Ontology too restrictive |
| B — Composition | Bounded patterns extend existing examples while preserving locks and truth states | Grammar or canon semantics inadequate |
| C — Variation | A local reroll can preserve selected facts and show affected dependencies | Authoring unreliable |
| D — Expressive range | Later evaluation shows varied worlds including absence cases, peaceful high fantasy and unusual blends | Sampling or library bias |
| E — Experience | Human reviewers find differences meaningful after names are removed; multiple perspectives remain intelligible | Content merely decorative or incoherent |
| F — Optional integration | One compatible locality can be elaborated without affecting unrelated canon; engine works without integration | Boundary too tightly coupled |
| G — Extension | New premise or entity type can be added using the documented extension mechanism | False claim of universality |

The initial implementation, if later authorized, can be small. Begin with a handful of realm types, a few dozen patterns and the essential authoring controls. Establish that the graph can represent all qualitative acceptance cases before attempting a large content library. Add generation modes and variation, then broaden the research-derived content. Only after evidence supports the central contracts should an integration layer or advanced storytelling planner be developed. This is a suggested dependency order, not a commitment to start coding now.

### 25.8 Risk register and unresolved choices

| Risk | Mitigation proposed by research | Remaining uncertainty |
|---|---|---|
| Forced realism | Make extraordinary premises first-class and apply only relevant laws | Exact formalism for scoped exceptions |
| Empty spectacle | Offer optional perspectives and meaningful associations | Artistic quality needs human judgment |
| Forced utility or overconnection | Allow unrelated entities, inert mysteries and absent relations | Expansion heuristics need evaluation |
| Random synonym substitution | Evaluate semantic structure and not merely vocabulary | Useful diversity measures must be developed |
| Hidden contradictions | Typed predicates, scope, time and claim separation | Choice of validation implementation |
| Infinite recursion | Explicit budgets, stop conditions, optional bindings | Defaults depend on intended output |
| Cultural stereotyping | Distinguish ancestry, individual traits, culture and institutions | Content review across source traditions |
| Canon drift | Preview, accepted records, stable IDs, branching and provenance | Storage/version architecture unchosen |
| Inadvertent imitation | Abstract reusable mechanisms; avoid reproducing distinctive lore | Originality review and source licensing |
| External generator mismatch | Optional bounded adapter; applicability check | Actual interface and capabilities unknown |
| Oversized first version | Prove representation and composition before content breadth | User priorities for first product needed |
| False universality | Treat taxonomy as extensible; document omissions and unsupported cases | No finite study establishes all possible genres |

Implementation decisions genuinely remain: data representation and validation formalism; whether patterns are purely declarative, programmatic, or hybrid; how optional language models propose text and facts; how much authoring is interactive versus automated; the actual civilization generator interface; and whether the first output is a structured world brief, editor, game-facing data package or several. No decision on these is required to complete the theoretical phases, and none is silently made here.

### 25.9 Proposed foundational principles — consolidated

- **Fantasy autonomy:** the narrative engine works without a realistic city or civilization engine.
- **Premise legitimacy:** impossible, mythic, symbolic and unexplained facts are legitimate inputs.
- **World before plot:** a setting may be complete without an adventure or conflict.
- **Composability:** narrative families are overlapping profiles; independent dimensions can be combined and scoped.
- **Entity pluralism:** existence need not imply biology, mortality, physical space or agency.
- **Power without participation:** ability does not entail ambition, hostility, control or action.
- **Heterogeneous reality:** multiple domains may have different laws; interactions are explicit.
- **Multiple routes to history:** generate forward, retrospectively or through meaningful historical anchors.
- **Legitimate mystery:** distinguish hidden, disputed, inaccessible and intentionally unanswered questions.
- **Coherence without realism:** respect established fictional commitments, not universal Earth-like rules.
- **Surprise without arbitrary contradiction:** rare combinations are not errors; locked incompatible facts require a decision.
- **Authorial sovereignty:** locks, exclusions, branches and revision are explicit; randomization does not override them.
- **Bounded elaboration:** generate detail in proportion to authoring needs; infinite fiction has finite representations.
- **Plural experiences:** wonder, tranquility, horror, craft, exploration, love, politics and adventure are all valid, and none is compulsory.
- **Separation of knowledge and canon:** research evidence, pattern proposals, in-world beliefs and accepted facts are distinct.
- **Optional grounded detail:** use the existing civilization engine where it helps and where its assumptions apply.

These are candidate foundational principles for review, not approved code requirements. They preserve the valuable material, anthropological and cultural work in phases 1–16 while reversing the assumption that civilizational simulation should be the universal foundation of fantasy.

### 25.10 Final research verdict

The earlier research asked how to generate realistic civilizations with extraordinary elements. The revised question is how to compose extraordinary worlds that may contain realistic civilizations. This reversal allows a world to begin with a gigantic structure, a deity's passing thought, a family of immortal beings or a landscape that has no physical explanation. It also preserves all the earlier lessons when ordinary life and detailed history matter.

The candidate architecture is a persistent semantic world model extended by a compositional narrative grammar and controlled by an author-facing composer. It supports multiple generation directions, conditional patterns, distinct ontologies, explicit mysteries, coherent historical anchors, manual and random authoring, and optional external elaboration. The research phases are complete for this planned installment. The hypothesis that this architecture produces compelling, diverse worlds remains to be tested in future authorized development. It is not an implemented or empirically validated engine.

## References and research provenance

[N1] Marie-Laure Ryan, *Possible Worlds, Artificial Intelligence, and Narrative Theory*, Indiana University Press; author's description and publisher record. https://marilaur.info/pwtext.htm ; https://iupress.org/9780253350046/possible-worlds-artificial-intelligence-and-narrative-theory/ — Distinction between actual storyworld and alternative mental/modal worlds. The proposed graph and epistemic records are design inferences.

[N2] Jason Grinblat, *Procedurally Generating History in 'Caves of Qud'*, Game Developers Conference, 2018, talk description. https://www.gdcvault.com/play/1024990/Procedurally-Generating-History-in-Caves — Event-first historical generation and retrospective explanation. This installment relies on the developer's talk description, not a full technical reproduction of the approach.

[N3] Freehold Games, *Caves of Qud Press Kit*. https://cavesofqud.com/press-kit/ — Developer's description of the combination of authored material and procedural simulations.

[N4] Harvard Library, *Library Research Guide for Folklore and Mythology: Folktale Classification and Structure*. https://guides.library.harvard.edu/folk_and_myth/indices — Secondary institutional guide to tale types and motif indexing, used for classification distinctions rather than reproducing index entries.

[N5] Hesiod, *Theogony*, translated by Hugh G. Evelyn-White, Perseus Digital Library, passage beginning at line 104. https://beta.perseus.tufts.edu/urn%3Acts%3AgreekLit%3Atlg0020.tlg001.perseus-eng2%3A104/ — Primary translated mythic text; cosmogony, primordial entities and genealogical relations. One tradition, not a universal account of mythology.

[N6] James Gurney, *How a map led to the Dinotopia concept*, June 2023. https://gurneyjourney.blogspot.com/2023/06/how-map-led-to-dinotopia-concept.html — Creator's account of developing geography, sapient dinosaurs and communication; supports extraordinary premise-led design, not a claim that he used a computational grammar.

[N7] Chaosium, *The World of Glorantha*, RuneQuest RPG Wiki. https://rqwiki.chaosium.com/glorantha/ — Official setting description of mythic reality, divine entities and everyday magic.

[N8] Noor Shaker, Julian Togelius and Mark J. Nelson, *Procedural Content Generation in Games*, Springer, 2016. https://doi.org/10.1007/978-3-319-42716-4 ; https://www.pcgbook.com/ — Textbook overview of constructive, grammar-based, planning, constraint-based and mixed-initiative generation; not evidence that any one algorithm is best for this project.

[N9] Kate Compton and contributors, *Tracery*, creator's repository and usage documentation. https://github.com/galaxykate/tracery — Symbolic grammar expansion as an authoring technique. This project proposes semantic persistence beyond text expansion.

[N10] Worldwalker Games / Wildermyth Wiki, *Event* and *Effects*. https://www.wildermyth.com/wiki/Event ; https://wildermyth.com/wiki/Effects — Documented targeting criteria, character roles and event outcomes. Used as a precedent for eligibility and contextual binding rather than reproducing game mechanics.

[N11] Wizards of the Coast, *D&D Basic Rules (2014), Appendix D: The Planes of Existence*. https://www.dndbeyond.com/sources/dnd/basic-rules-2014/appendix-d-the-planes-of-existence — Official historical edition; distinct planar categories, overlap and special rules. Not a claim about the latest rules edition.

[N12] Wizards of the Coast, *Zendikar*. https://magic.wizards.com/en/story/zendikar-plane — Official setting overview of floating terrain and extradimensional entities.

[N13] Blizzard Entertainment, *Shadowlands*, WoW Timeline chapter 38. https://worldofwarcraft.blizzard.com/en-gb/story/timeline/chapter-38 — Official narrative account of multiple afterlives and institutional organization.

[N14] Bandai Namco Entertainment, *A look into the history of Elden Ring's Lands Between: the Age of Gods*. https://en.bandainamcoent.eu/elden-ring/news/look-the-history-of-elden-rings-lands-between-the-age-of-gods — Publisher's account of the Shattering and altered order. This installment does not attempt a definitive interpretation of the complete lore.

[N15] Wizards of the Coast, *Lorwyn & Shadowmoor*. https://magic.wizards.com/en/story/lorwyn-and-shadowmoor-plane — Official account of the plane's earlier cyclical transformation. Later setting developments are not necessary to the design inference, which concerns changeable reality.

[N16] Mark O. Riedl and Robert Michael Young, *Narrative Planning: Balancing Plot and Character*, Journal of Artificial Intelligence Research 39 (2010), 217–268. https://doi.org/10.1613/JAIR.2989 ; https://ocs.aaai.org/Library/JAIR/Vol39/jair39-005.php — Abstract and publication record; causal progression and intentional character actions in narrative planning. The proposed use is optional and does not establish that every fictional being has humanlike intentions.

[N17] Antonios Liapis, Gillian Smith and Noor Shaker, *Mixed-initiative Content Creation*, author-hosted chapter adaptation. https://www.antoniosliapis.com/articles/pcgbook_mixedinit.php — Human/algorithm collaboration, used to inform composer design.

[N18] Gillian Smith and Jim Whitehead, *Analyzing the Expressive Range of a Level Generator*, 2010, PCG Workshop paper database abstract. https://pcgworkshop.com/database.php — Evaluation of generated diversity and input effects. Applying this to worlds is a proposed future evaluation, not an executed study.

[N19] Verlyn Flieger, *On Fairy Stories*, Tolkien Estate. https://www.tolkienestate.com/scholarship/verlyn-flieger-on-fairy-stories/ — Scholarly account of Tolkien's concept of sub-creation and secondary worlds; supports treating fantasy as an artistic world-making activity rather than empirical prediction.

[N20] Ursula K. Le Guin, *The Carrier Bag Theory of Fiction* and *Always Coming Home*, author estate site. https://www.ursulakleguin.com/the-carrier-bag-theory-of-fiction ; https://www.ursulakleguin.com/always-coming-home-book ; https://www.ursulakleguin.com/kesh-music — Non-hero-centered narrative and ethnographic presentation as alternatives to a compulsory central adventure. Consulted descriptive pages rather than reproducing the essay or book.

### Final limitations

The taxonomy and pattern registry are deliberately extensible and incomplete; they are not a comprehensive folklore database or an exhaustive genre classification. The references are a selected set of primary and scholarly descriptions, supplemented by prior phases; source verification did not extend to every work, edition or citation in the preserved master. The worked combinations and acceptance demonstrations are illustrative proposals, not outputs of running a generator. No simulations were run. No existing source files, code, knowledge graph, or realistic city/civilization generator were altered. The proposed architecture is independent of the existing generator, whose interface remains unexamined. The next meaningful step is review and explicit approval of the candidate specification before implementation.
