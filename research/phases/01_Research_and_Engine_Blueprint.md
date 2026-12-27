# Holistic Fantasy World Generation
## Comparative research, architectural blueprint, and three 2,000-year experiments

**Research foundation v0.1 | 26 December 2026**

**Central proposition: Generate worlds capable of producing stories, rather than stories with worlds pasted behind them.**

This paper proposes an original, extensible fantasy world engine. It studies ancient and medieval myths, novels, film, tabletop settings, authored roleplaying worlds and procedural systems. Its companion research graph contains **374 nodes, 1,187 directed relationships, 43 reference works, 63 source records, 16 fantasy profiles, 20 themes, 25 motifs, and 10 technology-period concepts**. A separate runnable prototype implements three contrasting 2,000-year world histories.

The paper separates documented creator methods, comparative interpretation, and proposed mechanics. Public descriptions are not access to unpublished world bibles. An authored game is not necessarily procedural, and all profile classifications are our analytical labels rather than absolute genre definitions. The initial scope is Western fantasy and works influenced by it, not a claim to represent all cultures' mythologies.

## 1. The principle of deep worldbuilding

The engine should know how a city eats, what its inhabitants need, how it was constructed, who maintains it, what technologies are accessible, what competing groups want, why local traditions exist, what its citizens believe and what actually happened. Conflict is a powerful story driver precisely because people and institutions already have things worth protecting, changing or contesting.

The guiding principles:

1. **World first, stories second.** Characters and stories are views into a persistent changing world. They can also cause changes.
2. **Materiality matters.** Geography, climate, water, food, transport, labor, infrastructure, technology and ecology establish tangible constraints, even in magical worlds. Fantastic exceptions must have consequences.
3. **Historical continuity.** Few things exist without earlier causes. Thousands of years needn't all be simulated at individual resolution, but meaningful transitions must leave legible traces.
4. **Plurality.** Peoples, cultures, institutions and ideas are diverse and changeable. Conflict, collaboration, care, invention, adaptation and ordinary continuity can all produce profound worlds.
5. **Truth differs from belief.** A miracle, a god, a legend and a historical source are not the same sort of fact.
6. **Fantasy is multidimensional.** Level of magic, tone, cosmic scope, divine truth, technology, personhood, era, and story scale are independently configurable.
7. **Reusability and originality.** Study generic techniques and archetypes from existing works, not copies of their specific maps, histories, characters, dialogue, plots or assets.

## 2. The historical genealogy of Western fantasy

These traditions overlap and influence each other. This is a comparative genealogy, not a rigid timeline.

| Tradition | How the world is presented | What to extract |
|---|---|---|
| Ancient myth and epic | Sacred stories, nature, divine agents, heroic travel, identity, family and social order | Cosmology, domain relationships, hospitality, fate, oaths, journeys, sacred places and competing myths |
| Norse and Germanic heroic traditions | Genealogies, remembered deeds, gods and the world's transformations | Intergenerational obligations, lineage, cosmic ages, landscape symbolism, historical memory |
| Medieval chivalric romance | Knights, royal courts, wondrous encounters, moral testing, divine or spiritual significance | Patronage, vows, succession, quests, reputation, meaningful moral choices |
| Folktales and fairy tales | Oral variations, ordinary or enchanted places, symbolic limits and supernatural bargains | Local story grammar, liminal sites, conditional taboos, trickery, choices and retellings |
| Gothic and weird traditions | Haunted spaces, inheritance, uncertain causes, dark pasts and transgression | Ambiguous evidence, history as atmosphere, old structures, symbolic or natural threats |
| Pre-Tolkien literary fantasy | Invented fairylands and pantheons, as in MacDonald and Dunsany; otherworldly rather than necessarily geopolitical | Dream logic, invented cosmologies, poetic names, different scales of environmental coherence |
| Sword and sorcery pulp | Early 20th-century personal adventure set against dangerous magic and imagined history | Local stories within long timelines, rare powers, ancient ruins, frontier and travel |
| Tolkien and literary secondary worlds | Geography, invented languages, historical ages and literature woven together | Historical depth, migration/linguistic evolution, material traces, layer-by-layer world bibles |
| Postwar literary variety before and alongside D&D | Different writers emphasize ambiguity, political economy, wonder, morality, ecology or satire | Distinct rules and themes, no single required fantasy structure |
| Tabletop RPG and wargame | Rules externalize capabilities, consequences, encounters and player choice | Modular procedures, character state, eligibility, repeatable mechanisms; rules of play need not be physical laws |
| Digital roleplaying | Fixed lore, environmental storytelling, player agency, or actual procedural history | Simulation, world state, asset systems, environmental evidence, reactive relationships, generated stories |
| Cross-cultural reinterpretation | Creators reimagine familiar Western motifs from other cultural and artistic viewpoints | Alternative framing, aesthetics, moral assumptions, interaction and storytelling styles |
| Illustrated naturalistic/speculative fantasy | Visual credibility, biology, settlements, designed objects and ecology | Map-first and body-aware material culture; civic and ecological alternatives to war |

Sources for these comparisons: [s_odyssey], [s_norse], [s_beow], [s_arth], [s_folk], [s_legend], [s_mac], [s_dun], [s_how], [s_tolk], [s_tolkl], [s_dnd], [s_ds2].

### 2.1 Knights and dragons: the simplest myth is a complete design problem

The medieval Saint George legend connects dragon-slaying with protection and religious symbolism [s_george]. Beowulf uses a treasure-guarding dragon within a broader heroic poem [s_beow]. Ancient Norse myth connects gods and supernatural forces with creation and cosmic destruction [s_norse]. These need not be expressed as a game of measurable spell damage or a species stat sheet.

A dragon can be a natural predator threatening herds, a sapient neighbor with territorial needs, a guardian of a site, a supernatural obligation, a symbol within a contested myth, a character in a children's tale, or a civilization. A knight can be a sworn protector, a ruler's agent, a wandering oath-breaker, a local honorary role, or a mythologized figure. A dragon's existence, dangerousness, intelligence, and portrayal are different questions. Combine answers with locally generated geography, historical evidence, institutions, obligations and culture. The simplest story can emerge from innumerable different historical situations.

### 2.2 Ten works for a foundational research library

No defensible objective ranking of the ten most important works exists. This is a curated reading list prioritizing breadth of research value, including ancient and medieval precursors rather than just modern novels.

| Work | Distinctive lesson |
|---|---|
| **1. The Odyssey** (traditionally Homer) | Mythic geography, homecoming, cunning, divine agency and sacred hospitality. Travel is a chain of obligations and encounters. [s_odyssey] |
| **2. The Poetic Edda** | Norse myth traditions, domains of the divine, fate, origins and world-ending change. Define creation and successive ages. [s_norse] |
| **3. Beowulf** | Heroic memory, kinship, obligation and monsters. Connect deeds, descendants, artifacts and the social meaning of loss. [s_beow] |
| **4. Le Morte d'Arthur**, Thomas Malory | Chivalric romance, duty, loyalty, vows, divided rule and legendary quests. Produce complex social relationships from simple obligations. [s_arth] |
| **5. Children's and Household Tales**, Brothers Grimm | Oral-story patterns, variable versions, extraordinary occurrences, prohibitions and cleverness. Generate conditional motifs rather than fixed scenes. [s_folk] |
| **6. Phantastes**, George MacDonald (1858) | A pre-Tolkien literary Otherworld shaped by imaginative transformation. Allow symbolic world premises, not just medieval realism. [s_mac] |
| **7. The Gods of Pegāna**, Lord Dunsany (1905) | Original pantheons and invented mythology before Tolkien's published epic. Generate cosmic domains, competing gods and mythic fragments. [s_dun] |
| **8. Conan stories and The Hyborian Age**, Robert E. Howard | An invented ancient chronology supports personal-scale sword-and-sorcery. Generate rich prior history even for a local adventure. [s_how] |
| **9. The Lord of the Rings and related legendarium**, J.R.R. Tolkien | Interconnected histories, geography, language, cultural memory and present existential crisis. [s_tolk], [s_tolkl] |
| **10. A Wizard of Earthsea**, Ursula K. Le Guin | Establish geography early but elaborate local detail as needed; sensory precision makes an impossible world plausible. [s_leg] |

**Second shelf, vital to the project:** A Song of Ice and Fire (history and dynastic politics), Discworld (urban institutions and social satire), Brandon Sanderson's fantasy (magic costs and rules), Redwall (ordinary community and nonhuman personhood), Dinotopia (cooperation, biological constraints and speculative civic design). Further research should include William Morris, C.S. Lewis, Fritz Leiber, Mervyn Peake, Michael Moorcock, Gothic literature and additional folklore traditions rather than claiming this list is comprehensive.

### 2.3 When real events become fantasy and myth

The British Library's treatment of Arthur demonstrates the uncertain historicity and enduring adaptability of legend [s_arth]. Howard explicitly prepared invented history as a background for fiction [s_how]. Martin describes drawing inspiration from history without directly mapping historical persons to fictional ones [s_mart]. Del Toro's Pan's Labyrinth intentionally mixes a historical setting with dark fable [s_pan]. These mechanisms differ: an adapted event, a composite historical inspiration, an invented prehistory, and an allegorical or symbolic interpretation are not equivalent. Do not conclude that every legend conceals a real historical event, or imply a particular author's allegory without evidence.

**Proposed historical-memory pipeline:**

    actual event -> witnesses -> recollection -> oral retelling
    -> written versions -> symbols, statues, ritual, songs
    -> political or religious reinterpretation -> contested histories

Store an actual event with causes, changes and evidence. Store each claim separately with speaker, date, audience, medium, confidence, interpretation, and supporting or conflicting evidence. The actual historical truth can be fixed, unresolved, or deliberately unknowable.

Original example: a reservoir collapse coincides with a rain rite. The engineering archive cites sediment and failed maintenance; a priestly chronicle blames an oath violation; downstream songs celebrate a rescuer. Centuries later, a monument, a festival, a shrine, and a water-rights dispute all descend from that same event. The player or reader may discover several incompatible versions without the generator making inconsistent canonical facts.

## 3. Comparative creator methods: literature and film

| Reference | Documented creator practice | Original engine lesson |
|---|---|---|
| Tolkien | Estate material describes maps and invented linguistic work as integral to worldbuilding. [s_tolk], [s_tolkl], [s_tolks] | Generate language families, dated maps, migration, cultural contact, place-name changes and history together. Do not copy distinctive names or languages. |
| Le Guin | Her essay describes drawing a map before writing, then discovering local details as her story reaches them. [s_leg] | Commit coarse facts and progressively materialize local content. Precision and relevance beat exhaustive exposition. |
| Robert E. Howard | The Hyborian Age provides fictional historical context for his stories. [s_how] | Generate the earlier world before selecting a local plot, but discard dated deterministic assumptions about peoples. |
| George R.R. Martin | Discusses real history as inspiration rather than simple allegory. [s_mart] | Simulate succession, kinship, rival legal claims, alliances, debt and livelihoods; let histories change from choices. |
| Terry Pratchett | In a Library of Congress interview, explains that attending to mundane city needs, like provisioning and plumbing, opens new fantasy stories. [s_prat] | Build the ordinary economy, social institutions, sanitation, provision and work. Treat satire as serious world systems seen through a comic lens. |
| Brandon Sanderson | Advice emphasizes story-relevant worldbuilding and limits on magical power. [s_sand], [s_sand2] | Every ability should have sources, conditions, costs, limitations, user access and consequences. |
| James Gurney, Dinotopia | Describes a relief map as a conceptual breakthrough, a fossil-inspired scope for creatures, and imagining sapient beings with different kinds of communication. His reflections emphasize vernacular urban design, technology choices and a reaction against excessively war-driven fantasy. [s_dino], [s_dino2] | Begin from biology, ecology and practical civic design. Generate nonhuman architecture and communication, interdependence, knowledge-sharing and challenges beyond battle. Treat this as speculative fiction, not evidence of actual prehistoric coexistence. |
| Brian Jacques, Redwall | Publisher and author FAQ provide examples of animal people, communal traditions, legends and food. [s_red], [s_redpub] | Generate ingredients, feasts, landscapes, seasonal celebrations, kitchens, kinship, memory and everyday care. The engine must not assign moral traits by species. |
| Weta Workshop, LOTR films | Workshop describes physical production of armor, props, costumes, prosthetics and miniature environments. [s_weta] | Compile purposeful material culture from resources, climate, bodies, historical age, craft and institutions. |
| Guillermo del Toro, Pan's Labyrinth | Dark fantasy and fairy tale are interwoven with a historical setting and oppression. [s_pan] | Generate nested perception and uncertain supernatural causes; make symbolism compatible with the lived social world. |
| The Green Knight | Costume designer Turzanska explains how historical research, fate, faith and selfhood inform her design work. [s_green] | Theme can shape visual language even when mythic design is not intended as archaeological precision. |
| The Dark Crystal | Creator/puppeteer-focused making-of documentary provides context for the physical production of its invented world. [s_crystal] | Make creatures, environments and practical objects feel mutually appropriate, rather than fitting every people into a human-centered template. |

Tolkien's integration is a benchmark, not an exclusive method. The engine should combine Le Guin's ability to leave room for later detail, Howard's historical background, Pratchett's urban logistics, Gurney's ecology, Sanderson's constraints, and film production's material design thinking.

## 4. Games and tabletop: comparative research

### 4.1 Authored RPGs and settings

| Game | Specific documented finding | Inferred reusable worldbuilding cycle |
|---|---|---|
| **Skyrim / The Elder Scrolls** | Bethesda documents dragon language as part of the world's detail and setting; GDC discussion describes iterative level design. [s_sk], [s_skiter] | Macro lore → regions → modular design and materials → places → discoveries → testing. Generate layered architecture and linguistic evidence that make history visible. |
| **Diablo IV** | Environment developers describe handcrafted distinct regions, grounded materials and architecture, climate, histories, lighting and contrasts between harsh landscape and refuge; separate story material establishes cosmology. [s_dia], [s_dialore] | Tone constraints → historical/geographic context → visual identity → local threats and refuge. Gothic darkness is independent from how powerful beings can be. |
| **The Witcher 3** | Official description emphasizes morally complex choices and consequences. [s_witch] | Folklore + local institutions + actual threat + competing accounts → meaningful alternatives. Monsters are not automatically an entire moral category. |
| **Baldur's Gate 3** | Developer describes world response to the player's character and developing choices. [s_bg] | History and world state + identities + actions → differentiated responses. |
| **Dragon Age** | BioWare's developer journal describes crafted varied regions and lore discovered through places, artifacts and companions. [s_da] | Shared world bible → selected locations and cultural layers → character-specific knowledge. |
| **Dark Souls** | Hidetaka Miyazaki explains fragmented storytelling and his exposure to Western fantasy literature and European architecture. [s_ds], [s_ds2] | Coherent hidden history → visible evidence → sparse stories and uncertainty. A Japanese creator's reinterpretation of European-inspired imagery is a distinct method rather than an imitation of Tolkien. |
| **Elden Ring** | Publisher describes a realm fractured by struggle over divine power and succession. [s_er] | Foundational order → historical rupture → geographically distinct successor powers → present consequence and discovery. |
| **World of Warcraft** | Developer panel summary connects design of regional inhabitants, culture, props, spells, environments and dungeons. [s_wow] | Generate coherent but internally diverse visual grammars, tied to historical chronology and regional culture. |
| **Guild Wars 2** | Official descriptions juxtapose distinct societies, biology, magical science and the need for allies. [s_gw] | Model different capability portfolios, mutual dependencies, learned traditions and institutions. Do not treat species as one personality or immutable culture. |
| **Pillars of Eternity** | Developer explains a new setting beginning with map, ancestry/nations/technology ideas and a premise about souls, followed by deity domains, relationships, symbols and manifestations. [s_pill] | Start from ontology and geography; generate laws, institutions, religions and conflicts based on how metaphysics actually works. |
| **Kingdoms of Amalur** | Publisher credits R.A. Salvatore with extensive fictional chronology. [s_amal] | Anchor ages and deep backstories, then elaborate the periods relevant to present conflicts. |
| **Pathfinder: Wrath of the Righteous** | Defined long-running supernatural catastrophe affects the world and prompts personal and institutional responses. [s_path] | Catastrophes can remain active long after an initiating event. Generate gradients, adaptation and competing goals across regions. |
| **D&D** | The Strong Museum connects fantasy roleplaying and statistical mechanics to early computer RPGs. [s_dnd] | Player choice, procedural encounters, character development and modular content provide a toolkit, not the universal physics of fantasy. |
| **Warhammer Fantasy / The Old World** | Designers explicitly describe The Old World as before a later apocalypse; magic institutions and interpeople teaching change after a crisis, while magical laws vary across provinces. [s_wh], [s_whmagic] | Generate region-specific magic laws, historical catalysts, different forms of governance, cross-cultural transfer and playable timelines prior to known events. |
| **Warhammer Age of Sigmar** | Games Workshop describes the destruction of a prior world, survivors and later realms with renewed conflict. [s_aos] | An apocalypse can reshape or replace geography and metaphysics; track continuity, transformation and identity beyond the former world. |

Next RPG research targets include Morrowind/Daggerfall, Ultima, Gothic, Planescape: Torment, Neverwinter Nights, RuneScape, Divinity: Original Sin, Fable, Dragon's Dogma as another cross-cultural example, and additional Pathfinder settings. These are candidates for subsequent research, not findings verified in this pass.

### 4.2 Actual systemic/procedural generation references

| Game/system | Documented technique | Proposal for our engine |
|---|---|---|
| **Dwarf Fortress** | Bay 12 documents generated persistent worlds and long histories, with technical detail about terrain/world generation available in the community wiki. [s_df], [s_dfgen] | Persistent geography and causal history; aggregate populations and events by importance. DF is much deeper than our initial prototype. Development roadmap items are not assumed to be shipped. [s_dfdev] |
| **Caves of Qud** | GDC 2018 describes generating historical events and rationalizing them rather than fully simulating history; GDC 2019 discusses linked village history, culture, architecture, inhabitants and quests. [s_qud], [s_qudv] | Blend actual causal simulation with event skeletons and coherent contextual elaboration. This is science-fantasy, an adjacent reference. |
| **Wildermyth** | Developer describes character aging and legacy; its event documentation describes eligible stories selected for situations. [s_wild], [s_wilde] | Eligibility-filtered templates, participant roles, consequences, character continuity. A random sequence of events alone is not a well-structured story. |
| **Battle Brothers** | Overhype discusses generated worlds and settlement goods dependent on location, factions and regional variation. [s_bb], [s_bbgeo] | Make towns geographically distinctive. Settlement function, resource access and trade routes affect what stories are possible. |
| **Crusader Kings III** | Simulated historical world emphasizing dynasties, people, power and legacy. [s_ck] | Model kinship, succession, alliances and competing authority. Its historical setting is not an example of full procedural geography. |
| **Bannerlord** | Simulated supply and demand and regional exchange across settlements. [s_banner] | Aggregate food, goods, transportation, disruption and demand into social and historical processes. Adjacent medieval sandbox. |
| **Age of Wonders 4** | Configurable realm traits and event system with conditions, contextual actors and choices. [s_aow], [s_aowe] | Composable profiles, conditional templates, and effects traceable to actual state. |
| **RimWorld** | Developer presents generated worlds and an AI storyteller ordering events in a colony simulation. [s_rim] | Optional pacing layer selecting meaningful situations in a real state, not imposing unrelated drama. Adjacent science fiction. |

A hybrid is preferable: use material and social simulation where causality matters; selectively generate key events; add context-aware storytelling, belief and interpretation; materialize fine detail only where requested. Procedural content evaluation is itself a research problem rather than a count of random possibilities [s_pcg].

## 5. Fantasy levels and independent axes

"High fantasy" may describe a secondary-world setting or sweeping epic stakes, whereas "low fantasy" may refer to fantastic intrusion into a familiar world or low everyday magical prevalence. The labels are inconsistent. Diablo's developers targeted grounded gothic darkness despite a major supernatural cosmology [s_dia], [s_dialore]. Tolkien's mythic stakes do not imply that ordinary inhabitants can routinely cast spells. Therefore, treat labels as presets rather than hard categories.

| Axis | Example choices |
|---|---|
| World ontology | Earth-like realm, secondary world, dream/liminal realm, multiple planes, nested realms, alternative natural laws |
| Magic availability | Absent, unverified, rare/local, specialists, widely available, industrial |
| Magic magnitude | Personal, settlement, regional, planetary, cosmological |
| Magic reliability/access | Ritual and uncertain, conditional gift, teachable, repeatable technology; restricted vs. shared knowledge |
| Magic cost | Rare resource, labor, preparation, energy, ecological impact, ethical obligation, fatigue, risk |
| Divine truth | Absent, unknown, distant, actively real, local spirits, falsely claimed |
| Divine influence | None, indirect, sporadic, contract-bound, ordinary but limited, world-shaping |
| Technology | Independent portfolios for material, energy, food, transport, information, health, construction, magic |
| Parahuman personhood | Humans only; varied fictional ancestries; sapient animals; spirits; constructs; unknown persons |
| Tone | Cozy, pastoral, chivalric, wondrous, tragic, Gothic, dark, grim, satirical |
| Scale | Domestic, local frontier, kingdom, continent, cosmos |
| Era / crisis | Origin, flourishing, pre-cataclysm, during, immediate aftermath, rebuilding, distant aftermath, cycles |
| Conflict orientation | Cooperative, investigative, political, ecological, military, spiritual, restorative |
| Presentation | Encyclopedic atlas, oral myth, fragments, journal, animated or illustrative, causal debug |

Sixteen profile nodes in the graph cover grounded legendary, rare magic, enchanted medieval, high-magic, epic, dark, sword-and-sorcery, fairy tale, post-cataclysm, magitech, cozy, cooperative, anthropomorphic, portal, satire and cosmic. They combine. **High magic + cozy + multispecies + absent gods + post-cataclysm** is valid. **Low magic + epic + active crisis + rare divine intervention** is also valid.

### 5.1 Comparing material implications

| System | Grounded/knightly | Low-magic | Institutional high magic | Active gods/cosmic | Arcane industry | Pastoral/cooperative |
|---|---|---|---|---|---|---|
| Food | Seasonal crops, livestock, fish, storage | Similar, rare local magic | Enhanced provision where reliable and accessible | Divine fertility or weather with bounds | Devices, material inputs and maintenance | Shared reserves and communal food labor |
| Weather | Ordinary meteorology and calendar | Occasional anomalies or omen | Specialists or protected districts | Intervention changes actual conditions if permitted | Measured weather manipulation or engineering | Seasons shape living, cuisine and care |
| Geography | Terrain, water and access | Rare sacred or anomalous sites | Arcane travel networks, localized anomalies | Impossible landscapes, scars, creation or transformation | Gates, reservoirs, supply networks | Accessible mixed settlements, ecologically designed paths |
| Economy | Land, labor, freight and exchange | Rare specialists and services | Licensing, education, uneven access | Religious rights, institutions and claims | Inputs, upkeep, expertise, technological dependency | Cooperation, conservation, reciprocity and negotiation |
| Technology | Craft and gradual experimentation | Mundane alternatives to rare magic | Magic and engineering complement or compete | Dependence on domains or cosmological changes | Domain-specific advanced networks | Useful technologies, intentional rejection or alternatives |
| Stories | Promises, justice, travel and heritage | Extraordinary events disrupt local life | Access, cultural traditions, changing laws | Faith, catastrophe, divine/mortal obligations | Repair, innovation, extraction, inequality | Care, exploration, festivals, community, ecological disputes |

## 6. Geography, weather, food and ecology

For an Earth-like baseline, USGS explains the water cycle and gravity-driven flow [s_water]; National Geographic shows how mountains and prevailing winds can cause rain shadows [s_rain]; FAO agro-ecological zoning assesses crop suitability from climate and soil requirements [s_fao]. Other fantasy laws are possible but should be declared. A deity creating a river is a different starting rule from a river forming naturally; either must consistently affect downstream systems.

### 6.1 Spatial and material world cycle

Realm -> landmass -> relief and seas -> watersheds -> climate and seasonality -> soils and biomes -> resources and hazards -> organisms -> settlements -> routes -> infrastructure and political regions.

This is a dependency graph, not only containment. Rivers cross borders; trade networks link distant sites; cultures and regions overlap. Generate correlated fields, derive areas from them, then choose population sites and material culture. Physical constraints set opportunities but do not determine belief, identity, moral worth or politics.

### 6.2 Food consumption as a real world system

Track usable freshwater, available energy and nutrients, species-specific life needs, production, storage, trade, processing, ecological renewal and waste. Human-like and fantastical species have requirements appropriate to their fictional biology or metaphysical mechanisms. Do not treat underground fungal food as infinite: living producers and consumers need viable energy and nutrients. A moonlight-fed being may depend upon astronomical cycles; this is a declared fantastic rule with settlement and seasonal implications.

A conceptual balance model:

    food_available = local_production + retained_stocks + imports
                     + validated_supernatural_supply - exports - losses
    provision_ratio = food_available / modeled_population_need
    next_stock = min(storage_capacity, max(0, surplus) * retention)

Crops depend on weather, season, soil, labor, knowledge, seeds, water, energy and tools. Food supports cities, craft specialization, travel, public works and institutions. Scarcity may create migration, innovation, cooperation, political dispute or coercion; do not automatically generate war. Different social groups may have unequal access even when total supply is sufficient.

Food is cultural as well as material: meals, ingredients, preservation, feast days, fasting, hospitality, cuisines, status, local specializations, rites, gardens and kitchens. Redwall is especially useful here [s_red]. Dinotopia supplies a thought experiment in shared society with deeply different forms of life [s_dino].

### 6.3 One geography, multiple results

Imagine a mountain range separating wet farmland from a dry basin. In a grounded setting, irrigation, springs and seasonal storage shape travel and trade. In low magic, an alleged rain rite may provide hope, political authority and tradition even if ineffective. In high magic, an engineered reservoir can change crop yield and settlement capacity but needs energy, operators, maintenance and materials. In a divine world, a real river spirit's jurisdiction may be bounded upstream, so intervention has downstream implications. If no gods exist, religious stories can still shape law and obligations without changing physical rain. During catastrophe, damaged infrastructure can lead to collaborative repair or competing interests. A ruined reservoir is not a random dungeon: it was originally an asset in a provision network.

## 7. Peoples, power and relationships

Use species/ancestry carefully. Fictional organisms may have truly distinct biology, unlike real human racial stereotypes. **Biology cannot determine intelligence ranking, moral worth, a single culture, technological advancement, or legal entitlement.** Model separate identities and personal diversity.

1. Species, ancestry, physiology, lifespan, mobility, senses, body dimensions, resource needs and individual variation.
2. Personhood and agency: actual or deliberately uncertain; distinct from legal recognition.
3. Culture: learned values, language, ritual, etiquette, knowledge, food, art, kinship and disagreements.
4. Religion or ideology: mutable beliefs overlapping cultures.
5. Polity, faction, guild, household and class: distinct affiliations and resources.
6. Capabilities: training, skill, equipment, infrastructure, magic access, logistics, allies and potentially inherited physical affordances.
7. Status and rights: laws, property, freedom, legal protections, access, and local political conditions.
8. Relationships: trade, kinship, friendship, migration, treaty, alliance, mistrust, competition, exploitation, resistance, reconciliation and mutual aid.

Generate relationship edges with time, scope, direction, strength, causes, visibility and evidence. Mixed cities, hybrid cultural traditions and diasporas must be possible. People of different ancestries can belong to one magical academy. People of the same ancestry can disagree about belief and political institutions.

### 7.1 Person versus monster

A monster can be a naturally dangerous non-sapient animal, a supernatural phenomenon, a creature capable of negotiation, a person demonized by prejudice, or a mythic symbol. These are not interchangeable. Represent actual agency, actual danger, asserted identity, legal recognition, biological needs, and a narrator's label separately.

A fictional society may engage in coercion, racism-like othering, forced labor or enslavement. Explore these through historically contingent systems of power, law, access, ideology, resistance, emancipation, repair and agency; do not assume every fantasy monster is an allegory or an author's intent. Avoid mapping real populations to inherently inferior or hostile species. The model can also generate cooperation and flourishing without a conflict over discrimination.

| Relationship | Possible cause and change |
|---|---|
| Trade and specialization | Resource access, different technologies or occupations; can create mutual dependence |
| Dominance or subordination | Monopoly of land, energy, transport, education, law or force; not biological superiority |
| Prejudice | Transmission of misleading historical claims, political incentives or unjust law |
| Religious divergence | Different interpretations of events or divine claims, sometimes negotiated, sometimes contested |
| Coercive labor | Institutional and legal power; resistance, reform, emancipation and accountability have actors |
| Coexistence | Shared infrastructure, accommodation of different bodies, translation, mixed households, mutual support |
| Competition | Overlapping resources, divergent goals, legitimate disputes; outcomes range from treaty to conflict |

### 7.2 Asymmetric capability and how traditions balance differences

Context matters. A large body plan could offer strength/reach but require more food, equipment and space. A smaller body could offer accessible movement through confined spaces but require adapted tools. Amphibious physiology might favor certain environments and create a need for wet shelters. These are conditional affordances of fictional organisms, not inherited culture or automatic combat rank.

Magic access depends on fit between mechanism and user, education, resources, location, tradition, legal status and equipment. A formally trained individual without natural magical aptitude may be effective with tools or engineering. A technically sophisticated society may rely on organized communication, medical care, transport and preparation; a place with little infrastructure may have deep ecological knowledge and resilient local techniques. Use portfolios and context rather than a universal "better species" score.

Guild Wars 2, Warhammer's changes in magical teaching, and Dinotopia's mixed societies provide comparative inspiration [s_gw], [s_whmagic], [s_dino]. They are not templates to reproduce.

## 8. Gods, metaphysics, magic, technology and science

### 8.1 God existence and influence

A religion can exist if gods do not. A deity may exist but never intervene. A verified miracle may still be interpreted differently. A machine, mortal or natural anomaly might be worshipped as a god. A pantheon may have real or merely claimed domains. Reality, belief, and political use of belief are separate.

| Divine ontology | Landscape | Society |
|---|---|---|
| Gods absent | No divine causation; ordinary or non-divine magic remains possible | Beliefs, prayer, rituals, law, community and politics still exist |
| Unknown/unresolved | Effects observed; actual divine cause intentionally not established | Competing interpretations, uncertainty, investigation, faith |
| Distant god(s) | Creation premise, cosmology; no predictable current intervention | Tradition, theology, institutions, political claims |
| Local spirits | If real, limited place/domain such as grove, spring or tide | Covenants, seasonal rituals, protected sites, caretakers, rights and obligations |
| Active deities | Bounded change to water, weather, ecosystems, landscape, souls or other declared domains | Festivals, priesthoods, authority claims, conflict, service, reform, theological disputes |
| False or constructed deity | Apparent miracles may have ordinary, magical or technological causes | Authority, worship and institutions can persist or change after discovery |

Obsidian's Pillars of Eternity developer discussion identifies domains, symbols, alliances, foes and manifestations as powerful design inputs that help establish organizations and conflicts [s_pill]. Norse creation/destroying mythology and Diablo/Warhammer cosmologies offer contrasting ways to link cosmic agents to events [s_norse], [s_dialore], [s_aos].

A deity record needs a truth policy, domain, scope, objectives, relationships, intervention budget, allowable manifestations, cost, jurisdiction, evidence and followers' interpretations. If a river deity alters rainfall, downstream agricultural effects must follow. If divine truth is unknown, text must not accidentally resolve it.

### 8.2 The magic/science continuum

Each actual magical mechanism requires:

    source -> access -> procedure -> target -> effect
           -> cost -> reliability -> limits -> side effects -> evidence

Magic can be a mysterious phenomenon, symbolic ritual, spiritual grant, inherited ability with individual variation, a lost artifact, a testable field, reproducible craft or industrial technology. It may simply be a belief claim. Science is a method for systematic observation and testing, not necessarily an opposite to magic. Engineering is application of repeatable capabilities. Ask: what does it do, what cannot it do, who controls it, what does it cost, how can it be verified, and what alternatives exist?

Water condensation magic might require energy, a special material and moisture. While a nearby society prefers hydraulic engineering, a magical academy may make devices available to farmers with training or licenses. Different trade-offs account for differential adoption. A successful weather device also creates repair workers, networks, monopolies or shared services, externalities and vulnerabilities. A world that allows genuinely limitless conjuration can be generated, but its material and social implications must be acknowledged.

### 8.3 Generating technological ages

Technological history is the evolution of **multiple capability portfolios**, not a single linear ladder. Names for ages may be retrospective; real societies do not all advance through the same sequence. Fictional civilizations can be highly capable in one field and limited in another, actively choose alternative practices, share discoveries, or lose infrastructure. The graph contains ten period concepts and eleven axis/dependency concepts.

| Capability domain | Examples of transitions | Conditions and consequences |
|---|---|---|
| Food | managed gathering/fishing, domestication, irrigation, preservation, intensive/magical production | Climate, skill, water, species, labor; settlement size, diet, environmental pressure |
| Materials | craft traditions, ceramics, metallurgy, alloys, composites | Resource access, energy, training, tools; trade, architecture, maintenance |
| Energy | labor, wind, water, fuel, mechanical, geothermal or arcane | Infrastructure, resources, skill; productivity, dependency and vulnerability |
| Transport | paths, ships, roads, canals, powered vehicles, magical gates | Engineering, geography, energy, safety, agreements; travel, migration, trade, access |
| Information | oral knowledge, writing, archives, copying, printing, communication networks | Language, media, education, infrastructure; scholarship, law, censorship, preservation |
| Medicine | care, sanitation, observation, reproducible remedies and magical treatment if real | Evidence, access, resources, training; public health, institutions and inequality |
| Construction | vernacular shelter, public works, precision engineering | Materials, labor, skills, tools, maintenance; cities, roads, water management |
| Arcane | anomaly, skilled ritual, reproducible craft, device, network | Verified rules, training, cost, materials; organizations, jobs, power distribution |

An innovation should record inventor or institution, problem, prerequisites, experimentation process, use, transfer, adoption constraints, refusal, diffusion, beneficiaries, displaced livelihoods, environmental effects and maintenance. Technology loss should record which dependencies disappeared or which knowledge is restricted. Bookkeeping, tools, maintenance and communication can survive while a more advanced energy network collapses. Never call surviving peoples less intelligent because they lack access.

Historical ages emerge from capability thresholds and qualitative change: an age of waterworks, an era of sail, a mixed-guild awakening, an industrial arcane era, a great disruption, an age of salvage and recombination. Different regions may label the same era differently based on local conditions. A 2,000-year history should track how these changes altered the balance of power among social groups, occupations, institutions and cultures, including who had access to new capabilities.

## 9. Ancient structures, civilizations and apocalypse

Structures must originally serve actual purposes. A great underground complex might once have been a mine, waterworks, granary, archive, burial place, refuge or energy system; later occupants may use it differently. Generate why the builders needed it, how they produced it, what materials and knowledge were available, who worked on it, how it was maintained, and how the landscape changed.

    original purpose -> planning -> construction -> use -> modification
    -> maintenance loss, destruction, abandonment or adaptive reuse
    -> decay or preservation -> later interpretation and discovery

| Structure | Origin and consequences |
|---|---|
| Reservoir/aqueduct | Supplies settlements; later breach, partial recovery, sacred attribution, disputes over water |
| Archive | Records law, observation, trade or religion; later incomplete documents and conflicting claims |
| Monument/tomb | Memory, worship, legitimacy; may be contested, preserved or repurposed |
| Fortress/bridge | Defense, jurisdiction, refuge, mobility or tolls; later administration or housing |
| Mine/workshop | Resource extraction and craft; knowledge and tools may outlast institutions |
| Observatory | Calendar, navigation, empirical inquiry, ritual; later findings can change claims |
| Arcane gate | Transport network serving real freight or communication needs; loss of power leaves an inert or reinterpreted structure |

Ancient civilizations do not universally possess greater knowledge. Some capabilities may have been impressive, others extremely limited. A successor society may use better tools or different technologies, even if the earlier architecture appears grander. Archaeological evidence is incomplete: material persistence is affected by climate, burial, salvage and reuse. A robust engine generates multiple historical strata.

### 9.1 Before, during, after — simultaneously

- **Pre-cataclysm/flourishing:** active networks, innovation, expansion, social tensions, ordinary life.
- **Pre-cataclysm/stressed:** warnings, disagreements, preparedness and uncertainty.
- **During:** cascading disruptions, resource and infrastructure changes, local survival, social adaptation, varying regional effects.
- **Immediate aftermath:** relocation, emergency food and shelter, broken infrastructure, uncertainty and surviving institutions.
- **Reconstruction:** rebuilding, reuse, technological recombination, new legal systems, migration, disputed interpretations.
- **Distant aftermath:** ruins, historically layered cultures, lost lore, reimagined rituals and renewed capabilities.
- **Cyclical:** repeated transformation produces traditions and preparedness or institutional fragility.

The Lord of the Rings exemplifies a present existential crisis layered over previous ages and remnants. Warhammer's official writers position The Old World before its later apocalypse and Age of Sigmar after the destruction of the earlier world [s_wh], [s_aos]. Elden Ring foregrounds a fractured prior order [s_er]; Dark Souls reveals history through traces rather than exhaustive exposition [s_ds]. The engine should allow threatened, flourishing and recovering regions at the same global date and multiple nested catastrophes across millennia.

## 10. Proposed world engine and data architecture

### 10.1 Three interconnected graphs

1. **Research knowledge graph** (the delivered database): reference sources, works, motifs, themes, profile controls, qualitative relationships and proposed mechanics. These are patterns, not world truths.
2. **Canonical world graph:** generated places, physical state, populations, assets, magical laws, capabilities, institutions, dates, people, relationships, events and causal traces. Canon can be fixed, versioned, expanded or forked.
3. **Epistemic/presentation graph:** believers, historical assertions, witnesses, oral traditions, evidence, rumors, legends, observations, discovery, access and uncertainty. Views of the same world can differ.

The runtime graph needs stable IDs and typed edges. Example entities: World, Realm, Region, Watershed, Resource, Species, Cohort, Individual, Culture, Language, Religion, ActualDeity, DeityClaim, MagicalLaw, Technique, Technology, Polity, Institution, Faction, Household, Structure, Artifact, Event, Age, HistoricalClaim, Evidence, StorySituation.

Relationship fields: source, target, relation_type, start/end year, geographic scope, direction, intensity, provenance, cause_event_ids, evidence_ids, confidence, truth/visibility policy. Not all edges are causal. Located_at, member_of, flows_to, trades_with, built_by, interprets, believes, supports and contradicts have distinct meanings.

A sample causal chain:

    mountain terrain -> rain shadow -> water constraints -> crop output
    -> food reserves -> trade dependence -> shared water agreement
    -> regional political institution -> archive records -> competing legend
    -> successor society investigates obsolete reservoir

### 10.2 Generation cycle and feedback

    profile compiler + laws/ontology
         |
    physical world -> ecology and bodies -> subsistence/economy
         |                                    |
         +------ magic/divine effects --------+
         |
    cultures, institutions and technologies
         |
    historical simulation: causal events, transitions, feedback
         |
    material history: artifacts, structures and archaeological layers
         |
    claims and traditions, theme planning, valid event candidates
         |
    atlas, map, story, local detail and observer-dependent disclosure

Generate the global/region-scale skeleton using coarse simulation. Add more detail at historically significant sites and dates, or as the user explores. Use stable seeds per subsystem/entity, versioned generators, and deterministic order of state transitions. Fine details cannot contradict earlier facts. Use event templates with triggers, required roles, constraints, state effects, costs, possible outcomes, consequence hooks and presentation. Theme planner ranks eligible events without overriding prerequisites. A separate narrative pacing layer can ensure interesting presentation; do not inject disconnected crisis after crisis.

Develop visual/cultural grammars from local climate, resources, body plans, technology, religion, historical layers and craft. A coastal settlement may have distinctive materials, wind protection and building plans; a mixed-species meeting space requires accessible seating, paths and communication. A magical workshop should show actual equipment and risks. Maps, ruins, objects, food and practices are evidence, not just decoration.

## 11. Initial three 2,000-year comparative histories

### 11.1 Method

The companion Python prototype runs with only the standard library. It uses controlled same-seed geography, four invented regions (wet vale, mountain ridge, dry basin, estuary coast), three invented ancestry cohorts, eight domain capability indexes, five trade corridors, food stocks and exchange, population dynamics, aggregate migration, institutional/infrastructure indexes, corridor relationships and agreements, and structure purpose/lifecycle. It uses 25-year epochs (81 snapshots including initial year per region). Output contains **972 region snapshots, 1,215 relationship snapshots, 777 recorded events, and 46 constructed sites** across three runs. Each year represents a coarse time step, not a detailed personal chronology.

All settings begin with 59k fictional inhabitants. The same deterministic seed (64129) produces shared weather perturbations. Profile changes include magic prevalence/reliability, access, cooperation, technological learning, deity truth, and shock parameters. Catastrophe dates and impacts are **deliberately configured scenario inputs**, not emergent forecasts. This is a stylized proof of concept, not calibrated demographic, ecological, archaeological or economic science. Food units and technology scores are abstract. Each profile changes several settings, so differences cannot be uniquely attributed to one variable.

### 11.2 Results

| World | Vows and Harvests | The Reservoir Crown | The Shared Shores |
|---|---|---|---|
| Profile | Grounded/low magic | High magical engineering | Cooperative ecological fantasy |
| Deities | Absent | Real, active and bounded | Unresolved |
| Configured main crisis | Dry cycle, year 1125 | Arcane network failure, year 1000 | Coastal inundation, year 1975 |
| Acute duration | 75 years | 150 years | 100 years, ongoing after year 2000 |
| Final phase | Distant recovery | Distant aftermath | Active calamity |
| Final population (thousands) | 218.5 | 302.7 | 211.8 |
| Worst regional food coverage | 59.5% | 36.5% | 46.3% |
| Region-epochs below 90% provisioning, out of 324 | 123 | 114 | 137 |
| Structures built | 14 | 18 | 14 |
| Ruins at year 2000 | 0 | 12 | 0 |
| Abandoned structures at year 2000 | 0 | 0 | 3 |
| Adaptively reused structures at year 2000 | 4 | 0 | 0 |
| Corridor agreements | 4 | 5 | 5 |
| Final mean arcane capability, illustrative 0–1 index | .052 | .595 | .141 |
| Events | 243 | 263 | 271 |

Population trend (thousands of fictional persons):

| Year | Vows and Harvests | Reservoir Crown | Shared Shores |
|---:|---:|---:|---:|
| 0 | 59.0 | 59.0 | 59.0 |
| 500 | 146.8 | 169.5 | 156.0 |
| 1000 | 176.2 | 216.6 | 193.4 |
| 1125 | 180.1 | 161.7 | 207.1 |
| 1500 | 203.7 | 253.5 | 229.3 |
| 1975 | 219.9 | 304.6 | 226.4 |
| 2000 | 218.5 | 302.7 | 211.8 |

### 11.3 What emerged in each world

**Vows and Harvests.** The first modeled regional exchange building opens near year 575; waterworks are constructed near 625 and archives from 925–975. The configured dry cycle begins in year 1125. In year 1150 four basin structures lose their original function: founding storehouse, waterworks, exchange and archive. In 1225 they are repurposed. Later historical claims include a religious explanation, even though deity truth is canonically absent. The user can generate a grounded adventure concerning an old water dispute, a duty to maintain a recovered resource, or a festival celebrating historical survival. Unlike a generic ruin, the structures had functional purposes and dates.

**The Reservoir Crown.** The reliable magical profile develops exchange buildings and waterworks earlier and creates actual arcane relay structures about years 925–975. Their original function is to distribute industrial arcane effects. In the configured year-1000 network failure, capacity falls, local infrastructure becomes inaccessible, food provision drops and the population declines. The verified river-domain deity provides two bounded upstream relief events at an institutional cost. Twelve structures ultimately become ruins; each retains its material purpose and event history. At the end, aggregate arcane capability has recovered noticeably, but former infrastructure remains. This is a world for inquiry into abandoned technology, changed social power, rebuilding, competing historical claims and dependency on a once-functioning technical system.

**The Shared Shores.** The cooperation-oriented world creates waterworks, regional exchanges and archives; all five corridor relationships formalize agreements before or by the end. Its magical capability remains modest. The late coastal catastrophe starts at 1975. Three coastal structures are abandoned, provision declines and relocation occurs. The current era is during the disaster, not merely after it. The communities have reasons to collaborate, years of history before the catastrophe and disagreements about its interpretation. A story may investigate claims, restore supply, relocate households, repair an institution or explore its possible past.

### 11.4 Comparison against major fantasy worlds

| Generated feature | Researched parallel | Difference or improvement needed |
|---|---|---|
| World A's ordinary provision and reused ruins | Redwall's feasts and communal life; Pratchett's provisioning and plumbing; Battle Brothers' settlement specialization | Need individual cultural traditions, recipes, household and civic life, readable chronicles and actual architecture. |
| World B's arcane infrastructure and historical rupture | Guild Wars 2's magical science; Warhammer's technological/magical changes; Elden Ring/Diablo's crises; Qud's artifacts and histories | Need actual device dependencies, institutional actors, social access, varied arcane laws, rich material evidence and regional religions. |
| World C's mixed community and ongoing disaster | Dinotopia's cooperative civic idea, Tolkien's contemporary crisis over earlier layers, Pathfinder's enduring disruption | Cooperation in this prototype is a coarse parameter. Need social institutions, political choices, individual agency, architecture and resource-sharing agreements with meaning. |
| All three's geographic causality and history | Dwarf Fortress simulation, Qud event-history synthesis, Wildermyth eligible narrative events, Skyrim's material traces | The model is far less detailed than DF. Event prose is template-level; no named characters, map, actual scene planner, cultural generation or art design yet. |
| Separation of evidence and truth | Folklore transmission, Souls fragmentary lore, Pillars' metaphysical world premise | Three basic claim templates demonstrate a distinction, not a full model of contradictory testimony and transmission. |

This experiment succeeds as a first demonstration of differentiated chronology and persistent structures, **not** yet as a complete world generator. Problems observed: food shortages remain frequent; many events are repetitive; technology changes via coarse numerical learning rather than specific invention prerequisite graphs; ancestry affects provision and cohort composition but not yet a complete legal, cultural or interpersonal model; trust and occupational access are aggregate indicators; ruined structures are not restored in the current model; crisis causes/dates are imposed; there are no individual rulers, household-level events, complex faiths, actual map visualization or narrative-quality text. The next test should compare a single changed parameter across controlled seeds rather than interpreting these three scenarios as proof of causation. Prototype results are not empirical history.

## 12. Database and implementation direction

The portable SQLite database is an indexed relational implementation of a typed graph; it does not require a dedicated graph server. The JSON contains the same node/edge data. Node kinds include sources, works, traditions, profiles, themes, motifs, geography, ecology, society, magic, divine ontology, history, technology, engine modules and original examples. Edge basis is explicitly classified as source reference, comparative analysis, scientific baseline, design inference, proposed preset, or original example. Most are **qualitative connections**, not executable simulation rules or universally established causes. They can be refined into predicates, effects and testable mechanics.

Tables:
- nodes: id, kind, label, description, properties_json.
- edges: id, source_id, relation, target_id, rationale, basis, evidence_source_id, condition_text.
- metadata, and human-readable graph_edges view.

Example SQL to examine how magic relates to ecology:

    SELECT source, relation, target, rationale, basis
    FROM graph_edges
    WHERE source_kind='magic' AND target_kind='ecology';

Find games, books and other works serving as research comparisons for divine ontology and historical events:

    SELECT source, target, rationale FROM graph_edges
    WHERE source_kind='reference_work'
      AND target_kind IN ('divinity','history')
    ORDER BY source, target;

Walk three directed steps from the rain-shadow concept (semantic relations, not necessarily causal):

    WITH RECURSIVE walk(id, depth, path) AS (
      SELECT 'g_rainshadow', 0, '|g_rainshadow|'
      UNION ALL
      SELECT e.target_id, w.depth+1, w.path||e.target_id||'|'
      FROM walk w JOIN edges e ON e.source_id=w.id
      WHERE w.depth<3 AND instr(w.path,'|'||e.target_id||'|')=0
        AND e.basis IN ('design_inference','scientific_baseline')
    )
    SELECT DISTINCT n.kind, n.label, w.depth
    FROM walk w JOIN nodes n ON n.id=w.id
    ORDER BY w.depth,n.label;

Query the technology capability domains and age transitions:

    SELECT source,relation,target FROM graph_edges
    WHERE source_kind='technology_period' OR source_kind='technology_axis';

### 12.1 Recommended module roadmap

- Typed core world graph and temporal event log; versioned seeds and revision/fork semantics.
- Profile compiler with orthogonal controls and condition validation.
- Geography, resources, climate, magical physical overrides, ecological and biological viability.
- Population and subsistence, dynamic economy, food reserves, logistics and institutional dependence.
- Culture, languages, people, relationships, law, access, institutions and personhood.
- Magical-law compiler and deity ontology/belief model.
- Innovation and technology dependency graph, diffusion and loss.
- Historical event and period engine, selective detail expansion, multiple crises and continuity.
- Archaeological lifecycle and material identity, evidence and competing claims.
- Thematic scenario/event planner, story consequences, discovery and visual presentation.
- Inspectable atlas, custom world editing, canonical facts and exports, evaluation harness.

### 12.2 Acceptance tests

1. Same seed, data and version reproduce the same results; edits preserve committed identity and expose effects.
2. Every persistent population has provision, trade or a documented shortage/adaptation.
3. Geography connects water, terrain, climate and route accessibility unless explicitly overridden.
4. Every magical effect has a valid mechanism or deliberate unresolved truth, defined limits and downstream effects.
5. Timeline and artifact provenance remain coherent. Former institutions have actual historical purpose.
6. Actual truth and claims are separable; inconsistent claims are permitted without corrupting canon.
7. No biological ancestry automatically determines moral character, learned skills, social status or culture.
8. Technology is multidimensional; specify prerequisites, institutional access, diffusion, rejection, upkeep and loss.
9. Support multiple simultaneously unfolding crises, continuities and recoveries at different regional scales.
10. Nonviolent themes and ordinary life are first-class: exploration, festivals, innovation, care, learning, trade, maintenance and cooperation.
11. Test many controlled seeds, coherence, variation, repetition, performance and interpretability, not just generated content quantity.
12. Generate only original world names, characters, geography, histories and assets.

## 13. Conclusion

The proposed engine is a **historical world simulator with a semantic research foundation and an interpretive narrative layer**. The objective is meaningful causality and a vast range of possible genres, from simple knights-and-dragons fairy tale to deep-history epic, speculative cooperative worlds, religious uncertainty, magical industry and cosmic catastrophe. Thousands of years of preparation can make a single room, feast, inscription or disagreement worth exploring.

**Next milestone:** an interactive, region-scale v0.2 world atlas in which the user locks a seed, selects independent fantasy axes, steps through centuries and inspects why an event occurred. First improve production and food balance, explicit invention prerequisites, social institutions, distinct culture and belief, and reconciled historical claims. Demonstrate that changing a single axis, such as the reliability of water magic, produces changed agriculture, infrastructure, political access, material culture and history. Add a map and comparative timeline. No need to simulate every individual on a planet before the engine can be meaningful.

## 14. Source register

The following references are linked in the paper. They are public scholarship, museum/archive context, creator descriptions, development documentation, publisher accounts and interviews. This is a selective initial research pass rather than exhaustive reading of every cited work. Comparative classifications and engine proposals are original analytical inferences, and the simulated histories are original examples.

- [s_df: Bay 12 Games, Dwarf Fortress features](https://bay12games.com/dwarves/features.html)
- [s_dfgen: Dwarf Fortress Wiki, world generation (community technical reference)](https://dwarffortresswiki.org/index.php/World_generation)
- [s_dfdev: Bay 12 development roadmap (aspirational features must not be treated as shipped)](https://bay12games.com/dwarves/dev.html)
- [s_qud: Jason Grinblat, GDC 2018: Procedurally Generating History in Caves of Qud](https://gdcvault.com/play/1025379/)
- [s_qudv: Bucklew and Grinblat, GDC 2019: End-to-End Procedural Generation in Caves of Qud](https://www.gdcvault.com/play/1026313/Math-for-Game-Developers-End)
- [s_wild: Worldwalker Games, Wildermyth press kit](https://www.wildermyth.com/press/sheet.php?p=wildermyth)
- [s_wilde: Wildermyth official wiki, Event Types](https://wildermyth.com/wiki/Event_Types)
- [s_bb: Overhype Studios, Worldmap Update](https://battlebrothersgame.com/worldmap-update-released/)
- [s_bbgeo: Overhype Studios, Worldmap Rework](https://battlebrothersgame.com/dev-blog-52-worldmap-rework/)
- [s_ck: Paradox, Crusader Kings III](https://www.paradoxinteractive.com/games/crusader-kings-iii/about)
- [s_banner: TaleWorlds, Bannerlord features](https://www.taleworlds.com/en/Games/Bannerlord/Features)
- [s_aow: Triumph, Age of Wonders 4: Realms](https://www.paradoxinteractive.com/games/age-of-wonders-4/news/age-of-wonders-4-dev-diary-4)
- [s_aowe: Triumph, Age of Wonders 4: narrative events](https://www.paradoxinteractive.com/games/age-of-wonders-4/news/age-of-wonders-4-dev-diary-6)
- [s_rim: Ludeon, RimWorld](https://rimworldgame.com/)
- [s_sk: Bethesda, Skyrim's Dragon language](https://elderscrolls.bethesda.net/en-US/news/1rL4bCScN6RYXaXQb4ownj/how-bethesda-game-studios-made-skyrims-dragon-language)
- [s_skiter: Joel Burgess, GDC 2014: iterative level design](https://www.gdcvault.com/play/1020777/Procedural-Content-Generation-for-Open-Worlds)
- [s_dia: Blizzard, Diablo IV environment quarterly update](https://news.blizzard.com/en-us/article/23788294/diablo-iv-quarterly-updatemarch-2022)
- [s_dialore: Blizzard, Diablo IV: A New Saga](https://news.blizzard.com/en-us/article/23952501/diablo-iv-inside-the-game-a-new-saga)
- [s_witch: CD Projekt Red, Witcher 3](https://www.thewitcher.com/us/en/witcher3)
- [s_bg: Larian, Baldur's Gate 3, character creation](https://baldursgate3.game/news/community-update-8-character-creation_9)
- [s_da: BioWare, Exploration Across Thedas](https://www.ea.com/games/dragon-age/dragon-age-the-veilguard/news/exploration-across-thedas)
- [s_ds: Miyazaki interview, PlayStation Blog: fragmented storytelling](https://blog.playstation.com/?p=202220)
- [s_ds2: Miyazaki interview, WIRED: Western fiction and European architecture](https://www.wired.com/story/dark-souls-3-hidetaka-miyazaki-interview)
- [s_er: Bandai Namco, Elden Ring story setting](https://en.bandainamcoent.eu/elden-ring/news/what-elden-ring-about)
- [s_wow: Blizzard, Art of World of Warcraft panel summary](https://news.blizzard.com/en-us/article/21187746/blizzcon-2017-world-of-warcraft-day-2-wrap-up)
- [s_gw: ArenaNet, The Races of Tyria](https://www.guildwars2.com/en/the-game/races/)
- [s_pill: Obsidian, Pantheon Design developer update](https://eternity.obsidian.net/eternity/news/update-40-orlan-first-look-and-ziets-on-pantheon-design)
- [s_amal: THQ Nordic, Kingdoms of Amalur](https://kingdomsofamalur.thqnordic.com/)
- [s_path: Owlcat, Pathfinder Wrath of the Righteous](https://wrath.owlcat.games/)
- [s_wh: Games Workshop, Old World designers on lore](https://www.warhammer-community.com/en-gb/articles/FqUEcNcs/old-world-almanack-designer-round-table-on-how-the-new-old-lore-was-written/)
- [s_whmagic: Games Workshop, Old World magic](https://www.warhammer-community.com/en-gb/articles/l0jgjaih/old-world-almanack-and-for-our-next-trick/)
- [s_aos: Games Workshop, history of Age of Sigmar](https://www.warhammer-community.com/en-gb/articles/8sENrpuQ/40-years-of-warhammer-golden-warriors-descend-upon-bolts-of-lightning/)
- [s_dnd: Strong Museum, genealogy of fantasy play](https://www.museumofplay.org/blog/a-genealogy-of-fantasy-play-with-a-special-nod-to-iceland/)
- [s_arth: British Library, King Arthur: fable, fact and fiction](https://www.bl.uk/stories/blogs/posts/king-arthur-fable-fact-and-fiction)
- [s_george: Metropolitan Museum of Art, Saint George and the Dragon](https://www.metmuseum.org/art/collection/search/467786)
- [s_beow: British Library, Beowulf manuscript](https://www.bl.uk/stories/blogs/posts/beowulf-online)
- [s_norse: World History Encyclopedia, Norse mythology](https://www.worldhistory.org/timeline/Norse_Mythology/)
- [s_folk: Library of Congress, Magic Tales](https://guides.loc.gov/folktales-oral-storytelling/jack-tales-magic-tales)
- [s_legend: Library of Congress, Legends and Belief Tales](https://guides.loc.gov/folktales-oral-storytelling/scary-stories)
- [s_mac: Encyclopedia of Science Fiction, George MacDonald](https://sf-encyclopedia.com/entry/macdonald_george)
- [s_dun: Encyclopedia of Science Fiction, Lord Dunsany](https://sf-encyclopedia.com/entry/dunsany_lord)
- [s_how: Robert E. Howard, The Hyborian Age](https://www.gutenberg.org/ebooks/42182)
- [s_tolk: Tolkien Estate, maps](https://www.tolkienestate.com/painting/maps/)
- [s_tolkl: Tolkien Estate, invented languages](https://www.tolkienestate.com/scholarship/carl-hostetter-tolkiens-invented-languages/)
- [s_tolks: Tolkien Estate, On Fairy Stories](https://www.tolkienestate.com/scholarship/verlyn-flieger-on-fairy-stories/)
- [s_leg: Ursula K. Le Guin, Plausibility in Fantasy](https://www.ursulakleguin.com/plausibility-in-fantasy-an-open-letter)
- [s_mart: George R. R. Martin, interview on worldbuilding and history](https://januarymagazine.com/profiles/grrmartin.html)
- [s_prat: Terry Pratchett, 2007 National Book Festival interview](https://www.loc.gov/static/managed-content/uploads/sites/22/2022/05/nbf07-pratchett.pdf)
- [s_sand: Brandon Sanderson, worldbuilding advice](https://faq.brandonsanderson.com/knowledge-base/do-you-have-advice-about-worldbuilding/)
- [s_sand2: Brandon Sanderson, Second Law of Magic](https://www.brandonsanderson.com/blogs/blog/sandersons-second-law)
- [s_dino: James Gurney, How a map led to Dinotopia](https://gurneyjourney.blogspot.com/2023/06/how-map-led-to-dinotopia-concept.html)
- [s_dino2: James Gurney, Q&A on Dinotopia design](https://gurneyjourney.blogspot.com/2020/09/questions-about-dinotopia-from-bruderhof.html)
- [s_red: Brian Jacques, official FAQ](https://www.redwall.org/faq.php?page=2)
- [s_redpub: Penguin Random House, Redwall](https://www.penguinrandomhouse.com/books/289822/redwall-by-brian-jacques/)
- [s_weta: Weta Workshop, Fellowship of the Ring](https://www.wetaworkshop.com/projects/the-lord-of-the-rings-the-fellowship-of-the-ring)
- [s_pan: Criterion, Guillermo del Toro's influences](https://www.criterion.com/current/posts/4265-guillermo-del-toro-s-influences)
- [s_green: Costume designer Malgosia Turzanska, The Green Knight](https://www.vogue.co.uk/arts-and-lifestyle/article/the-green-knight-costume-designer-interview)
- [s_crystal: Netflix, The Crystal Calls behind-the-scenes documentary](https://www.netflix.com/title/80238013)
- [s_water: USGS, water cycle](https://www.usgs.gov/faqs/what-earths-water-cycle)
- [s_rain: National Geographic, rain shadow](https://education.nationalgeographic.org/resource/rain-shadow/)
- [s_fao: FAO, agro-ecological zoning](https://www.fao.org/geospatial/our-focus/agro-ecological-zoning---land-evaluation/)
- [s_pcg: Shaker, Togelius and Nelson, Procedural Content Generation in Games](https://www.pcgbook.com/)
- [s_odyssey: Cambridge Guide to Homer, The Odyssey: An Overview](https://www.cambridge.org/core/books/abs/cambridge-guide-to-homer/odyssey-an-overview/87B5831A2781A4BC4F3C65737EAD93F9)

[s_df]: https://bay12games.com/dwarves/features.html
[s_dfgen]: https://dwarffortresswiki.org/index.php/World_generation
[s_dfdev]: https://bay12games.com/dwarves/dev.html
[s_qud]: https://gdcvault.com/play/1025379/
[s_qudv]: https://www.gdcvault.com/play/1026313/Math-for-Game-Developers-End
[s_wild]: https://www.wildermyth.com/press/sheet.php?p=wildermyth
[s_wilde]: https://wildermyth.com/wiki/Event_Types
[s_bb]: https://battlebrothersgame.com/worldmap-update-released/
[s_bbgeo]: https://battlebrothersgame.com/dev-blog-52-worldmap-rework/
[s_ck]: https://www.paradoxinteractive.com/games/crusader-kings-iii/about
[s_banner]: https://www.taleworlds.com/en/Games/Bannerlord/Features
[s_aow]: https://www.paradoxinteractive.com/games/age-of-wonders-4/news/age-of-wonders-4-dev-diary-4
[s_aowe]: https://www.paradoxinteractive.com/games/age-of-wonders-4/news/age-of-wonders-4-dev-diary-6
[s_rim]: https://rimworldgame.com/
[s_sk]: https://elderscrolls.bethesda.net/en-US/news/1rL4bCScN6RYXaXQb4ownj/how-bethesda-game-studios-made-skyrims-dragon-language
[s_skiter]: https://www.gdcvault.com/play/1020777/Procedural-Content-Generation-for-Open-Worlds
[s_dia]: https://news.blizzard.com/en-us/article/23788294/diablo-iv-quarterly-updatemarch-2022
[s_dialore]: https://news.blizzard.com/en-us/article/23952501/diablo-iv-inside-the-game-a-new-saga
[s_witch]: https://www.thewitcher.com/us/en/witcher3
[s_bg]: https://baldursgate3.game/news/community-update-8-character-creation_9
[s_da]: https://www.ea.com/games/dragon-age/dragon-age-the-veilguard/news/exploration-across-thedas
[s_ds]: https://blog.playstation.com/?p=202220
[s_ds2]: https://www.wired.com/story/dark-souls-3-hidetaka-miyazaki-interview
[s_er]: https://en.bandainamcoent.eu/elden-ring/news/what-elden-ring-about
[s_wow]: https://news.blizzard.com/en-us/article/21187746/blizzcon-2017-world-of-warcraft-day-2-wrap-up
[s_gw]: https://www.guildwars2.com/en/the-game/races/
[s_pill]: https://eternity.obsidian.net/eternity/news/update-40-orlan-first-look-and-ziets-on-pantheon-design
[s_amal]: https://kingdomsofamalur.thqnordic.com/
[s_path]: https://wrath.owlcat.games/
[s_wh]: https://www.warhammer-community.com/en-gb/articles/FqUEcNcs/old-world-almanack-designer-round-table-on-how-the-new-old-lore-was-written/
[s_whmagic]: https://www.warhammer-community.com/en-gb/articles/l0jgjaih/old-world-almanack-and-for-our-next-trick/
[s_aos]: https://www.warhammer-community.com/en-gb/articles/8sENrpuQ/40-years-of-warhammer-golden-warriors-descend-upon-bolts-of-lightning/
[s_dnd]: https://www.museumofplay.org/blog/a-genealogy-of-fantasy-play-with-a-special-nod-to-iceland/
[s_arth]: https://www.bl.uk/stories/blogs/posts/king-arthur-fable-fact-and-fiction
[s_george]: https://www.metmuseum.org/art/collection/search/467786
[s_beow]: https://www.bl.uk/stories/blogs/posts/beowulf-online
[s_norse]: https://www.worldhistory.org/timeline/Norse_Mythology/
[s_folk]: https://guides.loc.gov/folktales-oral-storytelling/jack-tales-magic-tales
[s_legend]: https://guides.loc.gov/folktales-oral-storytelling/scary-stories
[s_mac]: https://sf-encyclopedia.com/entry/macdonald_george
[s_dun]: https://sf-encyclopedia.com/entry/dunsany_lord
[s_how]: https://www.gutenberg.org/ebooks/42182
[s_tolk]: https://www.tolkienestate.com/painting/maps/
[s_tolkl]: https://www.tolkienestate.com/scholarship/carl-hostetter-tolkiens-invented-languages/
[s_tolks]: https://www.tolkienestate.com/scholarship/verlyn-flieger-on-fairy-stories/
[s_leg]: https://www.ursulakleguin.com/plausibility-in-fantasy-an-open-letter
[s_mart]: https://januarymagazine.com/profiles/grrmartin.html
[s_prat]: https://www.loc.gov/static/managed-content/uploads/sites/22/2022/05/nbf07-pratchett.pdf
[s_sand]: https://faq.brandonsanderson.com/knowledge-base/do-you-have-advice-about-worldbuilding/
[s_sand2]: https://www.brandonsanderson.com/blogs/blog/sandersons-second-law
[s_dino]: https://gurneyjourney.blogspot.com/2023/06/how-map-led-to-dinotopia-concept.html
[s_dino2]: https://gurneyjourney.blogspot.com/2020/09/questions-about-dinotopia-from-bruderhof.html
[s_red]: https://www.redwall.org/faq.php?page=2
[s_redpub]: https://www.penguinrandomhouse.com/books/289822/redwall-by-brian-jacques/
[s_weta]: https://www.wetaworkshop.com/projects/the-lord-of-the-rings-the-fellowship-of-the-ring
[s_pan]: https://www.criterion.com/current/posts/4265-guillermo-del-toro-s-influences
[s_green]: https://www.vogue.co.uk/arts-and-lifestyle/article/the-green-knight-costume-designer-interview
[s_crystal]: https://www.netflix.com/title/80238013
[s_water]: https://www.usgs.gov/faqs/what-earths-water-cycle
[s_rain]: https://education.nationalgeographic.org/resource/rain-shadow/
[s_fao]: https://www.fao.org/geospatial/our-focus/agro-ecological-zoning---land-evaluation/
[s_pcg]: https://www.pcgbook.com/
[s_odyssey]: https://www.cambridge.org/core/books/abs/cambridge-guide-to-homer/odyssey-an-overview/87B5831A2781A4BC4F3C65737EAD93F9
