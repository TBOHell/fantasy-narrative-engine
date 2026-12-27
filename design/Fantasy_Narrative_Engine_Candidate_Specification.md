# Fantasy Narrative Engine — Candidate Specification

Extracted from Phase 25 of the consolidated research. Proposed requirements for author review, not an implemented or approved architecture. The independent engine must remain usable without the existing civilization generator. Earlier research is preserved in the master volume.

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
