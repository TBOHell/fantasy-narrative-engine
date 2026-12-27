import json, sqlite3, collections, pathlib
P=pathlib.Path(__file__).parent
nodes={}; edges=[]; seen=set()
def add(id,kind,label,description,**props):
    assert id not in nodes,id
    nodes[id]={"id":id,"kind":kind,"label":label,"description":description,**props}
def block(kind,lines):
    for line in lines.strip().splitlines():
        id,label,desc=line.split("|",2)
        add(id,kind,label,desc)
def edge(a,r,b,why,basis="design_inference",source=None,condition=None):
    assert a in nodes and b in nodes,(a,b)
    k=(a,r,b)
    if k in seen: return
    seen.add(k)
    x={"id":f"E{len(edges)+1:04d}","from":a,"relation":r,"to":b,"rationale":why,"basis":basis}
    if source: x["source"]=source
    if condition: x["condition"]=condition
    edges.append(x)
def link(a,r,targets,why,basis="design_inference",source=None,condition=None):
    for b in targets.split(): edge(a,r,b,why,basis,source,condition)

sources = """s_df|Bay 12 Games, Dwarf Fortress features|https://bay12games.com/dwarves/features.html
s_dfgen|Dwarf Fortress Wiki, world generation (community technical reference)|https://dwarffortresswiki.org/index.php/World_generation
s_dfdev|Bay 12 development roadmap (aspirational features must not be treated as shipped)|https://bay12games.com/dwarves/dev.html
s_qud|Jason Grinblat, GDC 2018: Procedurally Generating History in Caves of Qud|https://gdcvault.com/play/1025379/
s_qudv|Bucklew and Grinblat, GDC 2019: End-to-End Procedural Generation in Caves of Qud|https://www.gdcvault.com/play/1026313/Math-for-Game-Developers-End
s_wild|Worldwalker Games, Wildermyth press kit|https://www.wildermyth.com/press/sheet.php?p=wildermyth
s_wilde|Wildermyth official wiki, Event Types|https://wildermyth.com/wiki/Event_Types
s_bb|Overhype Studios, Worldmap Update|https://battlebrothersgame.com/worldmap-update-released/
s_bbgeo|Overhype Studios, Worldmap Rework|https://battlebrothersgame.com/dev-blog-52-worldmap-rework/
s_ck|Paradox, Crusader Kings III|https://www.paradoxinteractive.com/games/crusader-kings-iii/about
s_banner|TaleWorlds, Bannerlord features|https://www.taleworlds.com/en/Games/Bannerlord/Features
s_aow|Triumph, Age of Wonders 4: Realms|https://www.paradoxinteractive.com/games/age-of-wonders-4/news/age-of-wonders-4-dev-diary-4
s_aowe|Triumph, Age of Wonders 4: narrative events|https://www.paradoxinteractive.com/games/age-of-wonders-4/news/age-of-wonders-4-dev-diary-6
s_rim|Ludeon, RimWorld|https://rimworldgame.com/
s_sk|Bethesda, Skyrim's Dragon language|https://elderscrolls.bethesda.net/en-US/news/1rL4bCScN6RYXaXQb4ownj/how-bethesda-game-studios-made-skyrims-dragon-language
s_skiter|Joel Burgess, GDC 2014: iterative level design|https://www.gdcvault.com/play/1020777/Procedural-Content-Generation-for-Open-Worlds
s_dia|Blizzard, Diablo IV environment quarterly update|https://news.blizzard.com/en-us/article/23788294/diablo-iv-quarterly-updatemarch-2022
s_dialore|Blizzard, Diablo IV: A New Saga|https://news.blizzard.com/en-us/article/23952501/diablo-iv-inside-the-game-a-new-saga
s_witch|CD Projekt Red, Witcher 3|https://www.thewitcher.com/us/en/witcher3
s_bg|Larian, Baldur's Gate 3, character creation|https://baldursgate3.game/news/community-update-8-character-creation_9
s_da|BioWare, Exploration Across Thedas|https://www.ea.com/games/dragon-age/dragon-age-the-veilguard/news/exploration-across-thedas
s_ds|Miyazaki interview, PlayStation Blog: fragmented storytelling|https://blog.playstation.com/?p=202220
s_ds2|Miyazaki interview, WIRED: Western fiction and European architecture|https://www.wired.com/story/dark-souls-3-hidetaka-miyazaki-interview
s_er|Bandai Namco, Elden Ring story setting|https://en.bandainamcoent.eu/elden-ring/news/what-elden-ring-about
s_wow|Blizzard, Art of World of Warcraft panel summary|https://news.blizzard.com/en-us/article/21187746/blizzcon-2017-world-of-warcraft-day-2-wrap-up
s_gw|ArenaNet, The Races of Tyria|https://www.guildwars2.com/en/the-game/races/
s_pill|Obsidian, Pantheon Design developer update|https://eternity.obsidian.net/eternity/news/update-40-orlan-first-look-and-ziets-on-pantheon-design
s_amal|THQ Nordic, Kingdoms of Amalur|https://kingdomsofamalur.thqnordic.com/
s_path|Owlcat, Pathfinder Wrath of the Righteous|https://wrath.owlcat.games/
s_wh|Games Workshop, Old World designers on lore|https://www.warhammer-community.com/en-gb/articles/FqUEcNcs/old-world-almanack-designer-round-table-on-how-the-new-old-lore-was-written/
s_whmagic|Games Workshop, Old World magic|https://www.warhammer-community.com/en-gb/articles/l0jgjaih/old-world-almanack-and-for-our-next-trick/
s_aos|Games Workshop, history of Age of Sigmar|https://www.warhammer-community.com/en-gb/articles/8sENrpuQ/40-years-of-warhammer-golden-warriors-descend-upon-bolts-of-lightning/
s_dnd|Strong Museum, genealogy of fantasy play|https://www.museumofplay.org/blog/a-genealogy-of-fantasy-play-with-a-special-nod-to-iceland/
s_arth|British Library, King Arthur: fable, fact and fiction|https://www.bl.uk/stories/blogs/posts/king-arthur-fable-fact-and-fiction
s_george|Metropolitan Museum of Art, Saint George and the Dragon|https://www.metmuseum.org/art/collection/search/467786
s_beow|British Library, Beowulf manuscript|https://www.bl.uk/stories/blogs/posts/beowulf-online
s_norse|World History Encyclopedia, Norse mythology|https://www.worldhistory.org/timeline/Norse_Mythology/
s_folk|Library of Congress, Magic Tales|https://guides.loc.gov/folktales-oral-storytelling/jack-tales-magic-tales
s_legend|Library of Congress, Legends and Belief Tales|https://guides.loc.gov/folktales-oral-storytelling/scary-stories
s_mac|Encyclopedia of Science Fiction, George MacDonald|https://sf-encyclopedia.com/entry/macdonald_george
s_dun|Encyclopedia of Science Fiction, Lord Dunsany|https://sf-encyclopedia.com/entry/dunsany_lord
s_how|Robert E. Howard, The Hyborian Age|https://www.gutenberg.org/ebooks/42182
s_tolk|Tolkien Estate, maps|https://www.tolkienestate.com/painting/maps/
s_tolkl|Tolkien Estate, invented languages|https://www.tolkienestate.com/scholarship/carl-hostetters-tolkiens-invented-languages/
s_tolks|Tolkien Estate, On Fairy Stories|https://www.tolkienestate.com/scholarship/verlyn-flieger-on-fairy-stories/
s_leg|Ursula K. Le Guin, Plausibility in Fantasy|https://www.ursulakleguin.com/plausibility-in-fantasy-an-open-letter
s_mart|George R. R. Martin, interview on worldbuilding and history|https://januarymagazine.com/profiles/grrmartin.html
s_prat|Terry Pratchett, 2007 National Book Festival interview|https://www.loc.gov/static/managed-content/uploads/sites/22/2022/05/nbf07-pratchett.pdf
s_sand|Brandon Sanderson, worldbuilding advice|https://faq.brandonsanderson.com/knowledge-base/do-you-have-advice-about-worldbuilding/
s_sand2|Brandon Sanderson, Second Law of Magic|https://www.brandonsanderson.com/blogs/blog/sandersons-second-law
s_dino|James Gurney, How a map led to Dinotopia|https://gurneyjourney.blogspot.com/2023/06/how-map-led-to-dinotopia-concept.html
s_dino2|James Gurney, Q&A on Dinotopia design|https://gurneyjourney.blogspot.com/2020/09/questions-about-dinotopia-from-bruderhof.html
s_red|Brian Jacques, official FAQ|https://www.redwall.org/faq.php?page=2
s_redpub|Penguin Random House, Redwall|https://www.penguinrandomhouse.com/books/289822/redwall-by-brian-jacques/
s_weta|Weta Workshop, Fellowship of the Ring|https://www.wetaworkshop.com/projects/the-lord-of-the-rings-the-fellowship-of-the-ring
s_pan|Criterion, Guillermo del Toro's influences|https://www.criterion.com/current/posts/4265-guillermo-del-toro-s-influences
s_green|Costume designer Malgosia Turzanska, The Green Knight|https://www.vogue.co.uk/arts-and-lifestyle/article/the-green-knight-costume-designer-interview
s_crystal|Netflix, The Crystal Calls behind-the-scenes documentary|https://www.netflix.com/title/80238013
s_water|USGS, water cycle|https://www.usgs.gov/faqs/what-earths-water-cycle
s_rain|National Geographic, rain shadow|https://education.nationalgeographic.org/resource/rain-shadow/
s_fao|FAO, agro-ecological zoning|https://www.fao.org/geospatial/our-focus/agro-ecological-zoning---land-evaluation/
s_pcg|Shaker, Togelius and Nelson, Procedural Content Generation in Games|https://www.pcgbook.com/"""
# Exact verified URL for Tolkien languages.
sources=sources.replace("carl-hostetters-tolkiens","carl-hostetter-tolkiens")
for l in sources.splitlines():
    i,t,u=l.split("|"); add(i,"source",t,"Research reference; consult original for full context.",url=u)
block("tradition","""
trad_myth|Ancient myth|Cosmology, heroes, divine conflict, explanations of natural and social order; sacred traditions are not simply novels.
trad_saga|Heroic saga and epic|Lineage, honor, hospitality, feud, fate, ancestral deeds and material memory.
trad_romance|Chivalric romance|Knightly quests, oaths, rulership, marvels, moral testing and courtly betrayal.
trad_folk|Folktale and fairy tale|Local or dreamlike settings, taboos, bargains, recurring motifs and oral variation.
trad_gothic|Gothic and weird fiction|Dread, inheritance, haunted spaces, uncertain causes and transgression.
trad_literary|Pre-Tolkien literary fantasy|Constructed fairylands and invented mythology, dream logic, symbolism and poetic language.
trad_pulp|Sword and sorcery pulp|Adventure, personal stakes, perilous magic and imagined historical backgrounds.
trad_secondary|Modern secondary-world epic|Linguistic, geographic, historical and social continuity in an invented world.
trad_tabletop|Tabletop RPG and wargame|Rules, character capabilities, encounters, campaign continuity and player decisions.
trad_digital|Digital RPG|Simulation or authored content, interactive discovery, character state, codices and consequences.
trad_cross|Cross-cultural reinterpretation|Creators transform familiar motifs through distinct historical, artistic and narrative traditions.
trad_illustrated|Illustrated naturalistic fantasy|Map, material culture, biology and sensory depiction as primary world information.
""")
block("profile","""
p_grounded|Grounded heroic/legendary|Ordinary physics and subsistence dominate; supernatural truth may be absent or unclear.
p_low|Low-magic secondary world|Rare consequential magic; ordinary farming, transport and politics remain central.
p_moderate|Enchanted medieval|Magic known but unevenly available; temples and specialists influence daily life.
p_high|High-magic secondary world|Magic materially changes daily institutions, ecology, transport or production.
p_epic|Epic/mythic|Large historical or cosmic stakes; can have low everyday magic.
p_dark|Dark/gothic|Dread, moral pressure, corruption and inherited consequences; independent of magic prevalence.
p_sword|Sword and sorcery|Personal agency, local danger, ancient remnants and extraordinary but dangerous magic.
p_fairy|Fairy-tale/folkloric|Symbolic rules, liminal geography, bargains, taboo and moral choice.
p_post|Post-cataclysm|Former systems shattered; survival, adaptation, archaeology and reconstruction.
p_magitech|Science-fantasy/arcane industry|Repeatable supernatural processes coexist with engineering and scientific inquiry.
p_cozy|Pastoral/cozy|Everyday care, community, domestic work, seasons, repair and belonging.
p_utopia|Cooperative/speculative|Institutional harmony and cross-species coexistence; nonviolent challenges.
p_animal|Anthropomorphic|Personhood inhabits animal-like bodies; ecology can be naturalistic or stylized.
p_portal|Portal/hidden-world|Worlds connected by controlled crossings; knowledge of other world may vary.
p_satire|Satirical fantasy|Comic examination of institutions, economy, belief and social contradictions.
p_cosmic|Cosmic fantasy|Vast metaphysical forces and unusual cosmology; conditions depart from ordinary physics.
""")
block("theme","""
t_duty|Duty versus desire|Personal desire conflicts with obligations.
t_power|Power and corruption|Control can incentivize abuse or create obligations.
t_memory|Memory and forgetting|What survives, who remembers and which histories are erased.
t_decline|Decline and renewal|Decay, repair, transitions and successor institutions.
t_hubris|Hubris and limits|Ambition surpasses ecological, moral or technical capacity.
t_fate|Fate versus agency|Prophecy, foreknowledge or a chosen role meets personal choice.
t_home|Home and belonging|Place, care, exile, migration, refuge and return.
t_other|Personhood and othering|Who is granted dignity, rights and recognition.
t_freedom|Freedom and coercion|Autonomy, slavery, serfdom, occupation and resistance.
t_justice|Justice and legitimacy|Contested law, rule, reparation and accountability.
t_knowledge|Knowledge versus authority|Who discovers, controls, suppresses or transmits knowledge.
t_tradition|Tradition and innovation|Inherited customs encounter new practices and pressures.
t_ecology|Ecological reciprocity|Material dependence and mutual obligations between inhabitants and habitat.
t_faith|Faith and doubt|Belief, evidence, competing interpretations and uncertainty.
t_cost|Sacrifice and consequence|Power or survival requires something valuable.
t_coexist|Coexistence and mutuality|Difference can produce interdependence rather than conflict.
t_survival|Survival and scarcity|Food, shelter, mobility, illness and social choices under pressure.
t_wonder|Wonder and discovery|Discovery, sublime scale and mystery.
t_grief|Grief and remembrance|Loss transformed into commemorations, obligations, institutions and art.
t_inequality|Unequal power and access|Institutional distribution of resources, technology and status.
""")
block("motif","""
m_dragon|Dragon encounter|Predator, guardian, neighbor, symbol or intelligent political actor; not automatically an enemy.
m_knight|Knight and vow|Personal code, patronage, military skill and obligations.
m_quest|Quest or pilgrimage|Travel organized around a need, promise, inquiry or devotion.
m_relic|Ancient relic|Object connected to a former maker, use, transmission and current interest.
m_ruin|Buried or abandoned site|Material traces of earlier occupation, purpose, transformation and decay.
m_lost|Lost knowledge|Tacit or written knowledge lost, restricted, misinterpreted or fragmented.
m_prophecy|Prophecy|Prediction, interpreted sign, deliberate fabrication or self-fulfilling expectation.
m_curse|Curse|Alleged or actual condition with origin, mechanism, symptoms, limits and remedies.
m_bargain|Supernatural bargain|Negotiated terms, ambiguous wording, trade-offs and enforcement.
m_taboo|Forbidden act|Cultural rule, risk, meaning or a genuine supernatural consequence.
m_hero|Folk hero|Person remembered differently by competing groups.
m_fallen|Fallen empire|Political order fails; populations, knowledge and artifacts continue or change.
m_sacred|Sacred landscape|Place with perceived or actual supernatural significance.
m_monster|Monster category|A label imposed by a group; biological danger and personhood require separate facts.
m_frontier|Frontier contact|Unequal encounter, settlement expansion, exchange and contested land.
m_hidden|Hidden realm|An inaccessible or unknown region with its own history.
m_pilgrim|Pilgrimage road|Ritual route connecting travel, commerce, devotion and institutions.
m_guild|Guild secret|Institution controls techniques, knowledge, licensing or apprenticeship.
m_heritage|Haunted inheritance|Current obligation or harm linked to past actions.
m_feast|Seasonal feast|Food sharing, celebration, status, ritual, labor and belonging.
m_renew|Rebuilding and repair|New uses for old structures, techniques and institutions.
m_bridge|Interpeople bridge|Translator, exchange port, marriage, shared institution or joint enterprise.
m_mythise|Mythologized event|Historical occurrence becomes morally or symbolically retold.
m_divwar|Divine conflict|Gods or claimed divine factions compete over world order.
m_chosen|Chosen or unwilling champion|Special role whose truth, legitimacy and acceptance may be disputed.
""")
block("geography","""
g_land|Landmass|Coastlines, plate history or declared fantastic origins.
g_elev|Elevation and slope|Terrain height and gradients affecting movement, wind and drainage.
g_rainshadow|Rain shadow|Orographic moisture differences across mountains.
g_watershed|Watershed|Hydrologic catchment with connected downstream drainage.
g_river|River network|Flow, wetlands, water access, crossing points, sediment and transport.
g_coast|Coast and islands|Coastal exposure, harbors, fisheries and sea routes.
g_forest|Forest|Tree cover, ecology, resources and habitat.
g_grass|Grassland|Pasture, seasonal water, mobility and cultivation potential.
g_desert|Arid zone|Water scarcity, soil and seasonal heat constraints.
g_mountain|Mountain range|Mineral, elevation and pass constraints; not inherently a cultural identity.
g_cave|Caves and subterranean terrain|Aquifers, darkness, ventilation, access and structural hazards.
g_soil|Soil and fertility|Nutrients, drainage, salinity and potential for crops.
g_climate|Regional climate|Long-term weather distribution.
g_weather|Daily/seasonal weather|Short-lived conditions and extreme events.
g_season|Seasonality|Annual cycles, growing periods, migration and rituals.
g_magicfield|Anomalous physical field|Defined departure from baseline natural laws with bounded effects.
g_divscar|Divine or magical landscape scar|Site altered by a supernatural event or interpreted as such.
g_route|Travel and trade corridor|Water or land path with travel cost, hazards, seasonal accessibility and freight capacity.
g_harbor|Natural harbor|Protected coastal access supporting shipping where resources permit.
g_hazard|Natural hazard|Flood, drought, earthquake, eruption, fire or storm with spatial impact.
g_oasis|Oasis or spring|Water concentration enabling life and travel in dry regions.
g_biome|Biome|Habitat classified from interacting climatic, soil and ecological conditions.
""")
block("ecology","""
eco_water|Freshwater access|Quantity, quality, accessibility and replenishment.
eco_energy|Energy and nutrient flow|Biological or supernatural energy source; not unlimited by default.
eco_foodchain|Food web|Producer, consumer, predator and decomposer relationships.
eco_species|Biological species|Traits, lifecycle, habitat, resource needs and variation.
eco_crop|Crop production|Crop suitability, labor, inputs, season and yield.
eco_livestock|Husbandry and herding|Feed, water, space, labor, reproduction and management.
eco_fish|Fishing and gathering|Resource stock, effort, seasons and sustainability.
eco_food|Food demand|Population-specific nutritional or fantastic requirements, consumption and scarcity.
eco_stock|Food storage|Spoilage, processing, preservation, capacity and reserve.
eco_trade|Trade and exchange|Flows of goods, prices or barter, costs, access and institutions.
eco_surplus|Surplus|Production minus use, reserves, losses and exports.
eco_famine|Food shortage|Demand exceeds available food stock and access; consequences vary.
eco_migrate|Migration|Movement due to seasons, opportunity, displacement, kinship or danger.
eco_settle|Settlement viability|Food, water, labor, safety, routes and institutions supporting population.
eco_disease|Disease and health ecology|Exposure, care and public health shaped by population and environment.
eco_carry|Carrying capacity|Dynamic supportable population based on available resources and technology.
eco_material|Building materials|Availability, labor, processing, transport, durability and cultural preferences.
eco_waste|Waste and sanitation|Handling refuse, sewage, contamination, recycling and public works.
eco_domest|Domestication or partnership|Mutual adaptation, training, dependency or exploitative captivity.
eco_resilience|Resilience|Diversified sources, reserves, redundancy, skills and mutual aid.
eco_menu|Cuisine and diet|Local ingredients, trade, ecology, status and traditions.
""")
block("society","""
soc_ancestry|Ancestry or lineage|Heritable traits and variation; no inherent culture, virtue or civilization score.
soc_person|Personhood|Agency and subjective interests; legal recognition is distinct.
soc_culture|Culture|Learned norms, language, values, skills, rituals and internal disagreement.
soc_identity|Identity|Multiple affiliations, self-understanding, chosen membership and external labels.
soc_language|Language|Communication, dialect, trade contact, scholarship and historical change.
soc_religion|Religious tradition|Beliefs, rites, myths, institutions and moral commitments regardless of deity truth.
soc_faction|Faction|Organized group with aims, assets, membership and constraints.
soc_state|Polity|Territorial or networked authority, laws, taxation and governance.
soc_house|Household and kinship|Familial or communal ties, caregiving, inheritance and residence.
soc_guild|Guild or academy|Training, standards, licensing, knowledge and institutional interests.
soc_temple|Temple or shrine|Rites, service, redistribution, memory, care or political authority.
soc_market|Market|Exchange, negotiation, infrastructure and social trust.
soc_law|Law and rights|Formal and customary rules; personhood, status and appeals.
soc_class|Social class|Wealth, status, occupations, obligations and inherited or earned privilege.
soc_prejudice|Prejudice and stereotype|Claims about groups; may be inaccurate, disputed or strategically propagated.
soc_servitude|Coercive labor/slavery|Institution and power relation, not biological characteristic; model resistance and agency.
soc_diplomacy|Diplomacy and agreements|Treaties, obligations, allies, negotiations and grievances.
soc_conflict|Conflict|Incompatible goals, scarcity, threat, ideology or rivalry; violent and nonviolent options.
soc_craft|Craft and apprenticeship|Skills, tooling, materials, tradition and transmission.
soc_military|Military doctrine|Logistics, leadership, organization, training, alliances and contextual capabilities.
soc_art|Art and design language|Visual motifs, craft, style, materials, religious and historical references.
soc_festival|Calendar and ritual|Seasonal events, remembrance, community, trade and belief.
soc_archive|Archive and knowledge institution|Records, oral traditions, scripts, preservation and access.
soc_memory|Collective memory|Unevenly preserved and interpreted history.
soc_infra|Infrastructure|Networks of roads, bridges, storage, water systems and public works.
soc_multispecies|Multispecies community|People with potentially distinct body plans, needs and rights living together.
soc_translation|Translation and accessibility|Cross-language and cross-body communication and design.
soc_specialize|Economic specialization|Comparative advantages, skills, trade and dependencies.
soc_displacement|Displacement|Movement and loss caused by upheaval, exclusion or environmental change.
soc_coop|Cooperation and mutual aid|Coordinated resources and goals beyond zero-sum competition.
soc_ritual|Ritual practice|Repeatable ceremonial action with symbolic or actual effects.
soc_revolt|Resistance and reform|Organized or individual change against coercion or institutions.
""")
block("magic","""
mag_none|No verified magic|All apparently supernatural effects have mundane, uncertain or non-existent mechanisms.
mag_rare|Rare and localized magic|Access limited to few people, places or events.
mag_common|Common institutional magic|Reliable enough to support ordinary practices; constrained by access and maintenance.
mag_source|Magical source|Energy, material, entity, intention, field or cosmological rule that enables effect.
mag_aptitude|Magical aptitude|Individual traits, training, tools and conditions; ancestry may affect physical access only if explicitly defined.
mag_ritual|Ritual magic|Effects require performance, timing, place, participants or symbolic conditions.
mag_artifact|Artifact magic|Power mediated by a crafted or found object with provenance and limits.
mag_element|Elemental/weather magic|Manipulation of a declared physical domain with magnitude and costs.
mag_heal|Healing magic|Changes disease, injury, lifespan or access to medical care under explicit constraints.
mag_growth|Growth and fertility magic|Changes plant or animal growth under explicit input, cost and availability rules.
mag_transport|Transport magic|Movement shortcuts, gates, flight, navigation or freight transfer.
mag_divine|Divine grant|Power contingent on an actual or alleged supernatural agent.
mag_necro|Death/ancestor magic|Deals with souls, remains or memory, subject to metaphysics and ethics.
mag_illusion|Perception magic|Alters perception, signals, memory or disguise; distinguish evidence from reality.
mag_counter|Countermagic and resistance|Interruption, safeguards or immunity contingent on mechanism and context.
mag_cost|Magic cost|Resource, risk, training, preparation, fatigue, ecological impact or social obligation.
mag_limit|Magic limitation|What a system cannot do, where and when it fails, and under what conditions.
mag_regulate|Magical regulation|Law, guild control, taboo, licenses, persecution or social bargaining.
mag_field|Magic distribution field|Spatial availability, strength, replenishment and variability.
mag_science|Empirical inquiry|Testing, observation, reproducibility, debate and explanation; compatible with magic.
mag_engineer|Arcane engineering|Repeatable effects embodied in devices and infrastructure.
mag_industry|Magical industrialization|Scaling reliable magic via organizations, labor, inputs and maintenance.
mag_transfer|Knowledge transfer|Teaching, migration, translation, theft, gift or loss of techniques.
mag_experiment|Experiment and failure|New knowledge from testing with defined uncertainty and possible consequences.
mag_tech|Technology portfolio|Separate capabilities for metallurgy, medicine, farming, transport, information, construction and energy.
mag_inherit|Inherited capability|Biological or metaphysical trait; distribution within ancestry and conditional access.
mag_access|Access to power|Individual availability determined by resources, training, legal status and opportunity.
""")
block("divinity","""
div_absent|No gods exist|Religions may still flourish; miracles are misattributed, fictional or non-divine.
div_unknown|Divine truth unresolved|Generator intentionally withholds or leaves truth unset, not an implicit confirmation.
div_distant|Existing but distant gods|Cosmological entities do not reliably intervene in mortal affairs.
div_active|Active deities|Agents capable of intervention with motives, bounds and conflicts.
div_local|Local spirits|Place-bound or community-linked agents with jurisdiction.
div_false|False/constructed divinity|Claimed god may be mortal, institution, machine, artifact or misunderstood force.
div_pantheon|Pantheon|Domains, affiliations, rivalries and competing roles.
div_domain|Divine domain|Claimed or actual sphere of influence, e.g. tides, harvest, law or dreams.
div_miracle|Miracle and manifestation|Observable event; provenance and interpretation separate from belief.
div_covenant|Covenant and obligation|Agreement alleged or actual between community and divine agent.
div_afterlife|Afterlife/soul model|Rules or unknowns for identity, death, memory and persistence.
div_reform|Schism and reform|Conflicting doctrine, authority, interpretation, rituals and social pressures.
div_sacredtime|Sacred calendar|Feasts, fasts, anniversaries, seasons, celestial events and ritual timing.
div_providence|Divine intervention budget|Bound conditions, geographic scope, costs, and response frequency.
""")
block("history","""
h_creation|Cosmogony and creation age|Actual or contested beginning, forces, initial material conditions.
h_found|Settlement/culture founding|Migration, resources, alliances and founding memory.
h_expansion|Expansion and connection|Trade, population growth, diplomacy, conquest or migration.
h_floruit|Flourishing age|Accumulated infrastructure, knowledge, institutions and exchange.
h_decline|Decline and fragmentation|Multiple pressures, regional variability and institutions in transition.
h_pre|Pre-cataclysm|Stable or stressed systems with possible warnings and uneven awareness.
h_during|Active cataclysm|Disruption propagates through networks; simultaneous survival and continuity.
h_after|Immediate aftermath|Population shifts, repair, food stock, hazards and contested succession.
h_rebuild|Reconstruction|New social arrangements, salvage and adaptation.
h_remote|Distant aftermath|Old crises become layer, myth, archaeology, legacy or contested evidence.
h_cycle|Recurring transformation|Repeated environmental or social shocks; not inevitable destiny.
h_catastrophe|Cataclysm event|Natural, political, ecological, technological, supernatural or compound disruptive occurrence.
h_ancient|Ancient civilization|Former institutions and populations with capabilities and limits; not inherently more advanced.
h_site|Historical structure|Built for a function with materials, labor, maintenance and later uses.
h_abandon|Abandonment|Loss of access, usefulness, population, resources or legitimacy.
h_reuse|Adaptive reuse|New inhabitants reinterpret or repurpose earlier structures.
h_ruination|Decay and preservation|Weathering, burial, collapse, repair, salvage, climate and materials.
h_evidence|Evidence and records|Artifacts, landscapes, documents, testimony and absences.
h_claim|Historical claim|Assertion made by a person/group; evidence, uncertainty and perspective attached.
h_myth|Myth transmission|Oral, written, ritual and visual transformation of events and values.
h_diffuse|Diffusion and innovation|Technology and customs spread, diverge, hybridize or are lost.
h_succession|Succession crisis|Competing authority, inheritance norms, political opportunity and law.
h_disaster|Environmental shock|Local/regional effects on production, infrastructure, mobility and belief.
h_loss|Loss of capability|Dependencies fail, institutions dissolve, experts disappear, materials scarce.
h_survive|Continuity|Communities, skills, infrastructure or knowledge persist through change.
h_archaeology|Archaeology and investigation|Infer earlier activity from material and documentary evidence; uncertainty remains.
h_relicnet|Artifact provenance chain|Maker, function, custody, repairs, reuse and current owner/location.
h_event|World event|Dated causal change with participants, location, state effects, witnesses and evidence.
""")
block("engine","""
e_config|World profile compiler|Combines independent axes and resolves incompatible premises before generation.
e_physics|Physical world generator|Land, elevation, water, climate, hazards, magical overrides.
e_biology|Population/ecology generator|Resource needs, habitats, food web and species diversity.
e_econ|Subsistence and economy model|Food balance, goods, routes, production, reserves and trade.
e_culture|Culture and institution generator|Languages, norms, identities, beliefs, institutions and material design.
e_magic|Metaphysics and ability generator|Sources, access, powers, laws, costs, constraints and interactions with technology.
e_divinity|Ontology and belief engine|Objective supernatural state, faith, doctrine, claims and manifestations.
e_history|Historical engine|Bounded causal event generation with state updates, provenance and age transitions.
e_ruins|Material history generator|Structures, original functions, abandonment, adaptive reuse, evidence and survival.
e_claims|Knowledge and testimony model|Preserves facts, viewpoints, contested claims, rumor and discovery.
e_theme|Theme and trope planner|Prioritizes thematic tensions and conditional motifs, not mandatory plot.
e_scene|Event/story selection|Eligible authored templates bind to entities and causal state, with outcomes.
e_visual|Material/visual identity compiler|Buildings, objects, food, clothes, scripts, weather cues and historical traces.
e_validation|World validator|Checks consistency, viability, chronology, references, originality and quality.
e_expand|Lazy detail generation|Materializes lower-scale details reproducibly while respecting existing facts.
e_seed|Determinism and revision tracking|Stable keys, versioned generators, seeds, provenance of edits, replay.
e_graph|Typed world graph|Runtime nodes and temporal edges representing state and evidence.
e_library|Research knowledge graph|Reference works and generic patterns separate from canonical world instances.
e_narration|Presentation and disclosure|Observer-dependent lore, descriptions, maps, signs, stories and alternatives.
e_tests|Evaluation harness|Structural checks, profile differentiation, coverage, human review and multi-seed performance.
""")
block("reference_work","""
w_arth|Arthurian romance / Malory|Chivalric oath, divided loyalties and contested legendary rulership.
w_george|Saint George and the Dragon legend|Dragon-slayer narrative connecting monster threat, protection and religious symbolism.
w_beow|Beowulf|Old English epic of heroism, monstrous encounters and a treasure guardian.
w_norse|Norse myth and Eddic tradition|Creation, divine domains, interconnected realms and cosmic end.
w_folk|European fairy tales / Grimm tradition|Oral versions, wondrous objects, social trials, transformations, prohibitions.
w_mac|Phantastes|Early literary fantasy built around a transformative dreamlike journey.
w_dun|The Gods of Pegana|Invented pantheon and otherworldly mythic vignettes.
w_how|Conan / The Hyborian Age|Pulp sword-and-sorcery with invented historical chronology.
w_tolk|Tolkien's legendarium|Integrated maps, language, myth, history, landscapes and moral stakes.
w_leg|Earthsea|Secondary-world geography with selective elaboration, magic and vivid ordinary details.
w_mart|A Song of Ice and Fire|Dynastic rivalry, historical inspiration, consequences and competing perspectives.
w_prat|Discworld|Institutional satire, urban functions and the social implications of fantasy.
w_sand|Sanderson's fantasy works|Explicit limitation, cost, and story-relevant consequences of magic.
w_dino|Dinotopia|Illustrated speculative coexistence built from geographic, biological and civic premises.
w_red|Redwall|Anthropomorphic medieval community and seasonal cuisine, heroic legends, conflict and continuity.
w_film_lotr|Peter Jackson Lord of the Rings films|Physical culture made coherent through costumes, props, environments and built artifacts.
w_pan|Pan's Labyrinth|Dark fable interwoven with historical oppression and imaginative interpretation.
w_green|The Green Knight|Reimagined Arthurian myth using visual design to explore fate, faith and selfhood.
w_crystal|The Dark Crystal / Age of Resistance|Distinct invented world whose creatures and material reality are constructed by designers and puppeteers.
w_dnd|Dungeons & Dragons|Tabletop procedures, imagination, dice and player-directed fantasy adventure.
w_wh|Warhammer Fantasy / The Old World|Shared historical wargame setting set before a known existential crisis.
w_aos|Warhammer Age of Sigmar|New realms and surviving legacies after an earlier world's end.
w_df|Dwarf Fortress|Generated geography, persistent historical events, sites and civilizations.
w_qud|Caves of Qud|Adjacent science-fantasy example of event-first history and linked local generation.
w_wild|Wildermyth|Context-aware narrative events and career-long character evolution.
w_bb|Battle Brothers|Procedural geography, local economies and faction interaction.
w_ck|Crusader Kings III|Adjacent historical dynastic simulation, political relationships and succession.
w_banner|Mount & Blade II: Bannerlord|Adjacent medieval sandbox with economic interdependence and settlement state.
w_aow|Age of Wonders 4|Configurable realm traits and context-sensitive event system.
w_rim|RimWorld|Adjacent sci-fi storyteller coupling simulated conditions and paced events.
w_sk|The Elder Scrolls V: Skyrim|Authored regional setting, layered traces, language and modular level production.
w_dia|Diablo IV|Gothic dark fantasy, cosmological crisis, distinct environments and handcrafted regional identity.
w_witch|The Witcher 3|Morally ambiguous dark fantasy of consequence and monster encounters.
w_bg|Baldur's Gate 3|Authored D&D world adapting to character choices and party interactions.
w_da|Dragon Age|Persistent setting across titles and lore disclosed through places and companions.
w_ds|Dark Souls series|Japanese reinterpretation of European-inspired fantasy with fragmented discovery.
w_er|Elden Ring|A fractured order, mythic history and a vast authored landscape.
w_wow|World of Warcraft|Long-running high-fantasy setting, regional cultural design and faction identities.
w_gw|Guild Wars 2|Distinct societies, biologies, magical science and interdependence.
w_pill|Pillars of Eternity|New setting built around souls, religious systems, gods and contested metaphysical questions.
w_amal|Kingdoms of Amalur|Authored deep chronology and fate/immortality themes.
w_path|Pathfinder: Wrath of the Righteous|Active supernatural disaster, political and personal responses.
""")
# Source links with concrete scope: descriptive evidence vs design inference.
works="""w_arth:s_arth
w_george:s_george
w_beow:s_beow
w_norse:s_norse
w_folk:s_folk,s_legend
w_mac:s_mac
w_dun:s_dun
w_how:s_how
w_tolk:s_tolk,s_tolkl,s_tolks
w_leg:s_leg
w_mart:s_mart
w_prat:s_prat
w_sand:s_sand,s_sand2
w_dino:s_dino,s_dino2
w_red:s_red,s_redpub
w_film_lotr:s_weta
w_pan:s_pan
w_green:s_green
w_crystal:s_crystal
w_dnd:s_dnd
w_wh:s_wh,s_whmagic
w_aos:s_aos
w_df:s_df,s_dfgen,s_dfdev
w_qud:s_qud,s_qudv
w_wild:s_wild,s_wilde
w_bb:s_bb,s_bbgeo
w_ck:s_ck
w_banner:s_banner
w_aow:s_aow,s_aowe
w_rim:s_rim
w_sk:s_sk,s_skiter
w_dia:s_dia,s_dialore
w_witch:s_witch
w_bg:s_bg
w_da:s_da
w_ds:s_ds,s_ds2
w_er:s_er
w_wow:s_wow
w_gw:s_gw
w_pill:s_pill
w_amal:s_amal
w_path:s_path"""
worksrc={}
for line in works.splitlines():
    w,ss=line.split(":"); worksrc[w]=ss.split(",")
    for s in worksrc[w]: edge(w,"documented_by",s,"Reference consulted for this work's documented context or creator process.","source_reference",s)
# Work comparisons are interpretations, not assertions of private implementation.
for line in """w_arth|trad_romance|p_grounded p_epic|m_knight m_quest h_succession t_duty t_fate
w_george|trad_romance|p_grounded p_fairy|m_dragon m_knight soc_religion t_faith t_duty
w_beow|trad_saga|p_epic p_grounded|m_dragon m_hero m_relic t_memory t_duty
w_norse|trad_myth|p_cosmic p_epic|h_creation h_catastrophe div_pantheon div_domain m_divwar
w_folk|trad_folk|p_fairy|m_taboo m_bargain m_quest m_curse m_mythise
w_mac|trad_literary|p_fairy p_portal|m_hidden t_wonder t_cost
w_dun|trad_literary|p_cosmic p_epic|div_pantheon div_domain h_creation m_prophecy
w_how|trad_pulp|p_sword p_low|h_ancient m_fallen h_catastrophe m_ruin t_power
w_tolk|trad_secondary|p_epic p_low|soc_language g_land h_ancient h_remote h_during t_decline t_cost
w_leg|trad_secondary|p_moderate|g_coast soc_language mag_limit e_expand t_knowledge
w_mart|trad_secondary|p_low p_epic|h_succession soc_house soc_diplomacy h_claim t_power t_justice
w_prat|trad_secondary|p_satire|eco_food eco_waste soc_multispecies soc_class soc_market t_inequality
w_sand|trad_secondary|p_high p_magitech|mag_limit mag_cost mag_access t_knowledge
w_dino|trad_illustrated|p_utopia p_animal|eco_species soc_multispecies soc_translation soc_infra g_land t_coexist t_ecology
w_red|trad_secondary|p_animal p_cozy p_grounded|m_feast m_hero soc_house soc_temple eco_menu t_home t_duty
w_film_lotr|trad_secondary|p_epic|soc_art eco_material e_visual h_site
w_pan|trad_cross trad_folk|p_dark p_fairy|h_myth h_claim m_hidden t_faith t_power
w_green|trad_romance trad_cross|p_fairy p_grounded|m_knight m_bargain t_fate soc_art
w_crystal|trad_illustrated|p_high p_cosmic|e_visual eco_species soc_art div_domain
w_dnd|trad_tabletop|p_high p_epic|m_quest mag_aptitude mag_limit e_scene
w_wh|trad_tabletop|p_dark p_epic p_moderate|h_pre h_during mag_regulate mag_transfer m_divwar
w_aos|trad_tabletop|p_cosmic p_post|h_after h_rebuild h_survive div_active
w_df|trad_digital|p_moderate|e_history e_physics e_graph e_ruins
w_qud|trad_digital|p_magitech p_post|e_claims e_culture e_ruins e_expand h_event
w_wild|trad_digital|p_moderate|e_scene t_memory soc_house m_hero
w_bb|trad_digital|p_low p_sword|e_physics e_econ eco_trade g_route soc_faction
w_ck|trad_digital|p_grounded|soc_house h_succession soc_diplomacy e_history
w_banner|trad_digital|p_grounded|eco_trade soc_market e_econ soc_infra
w_aow|trad_digital|p_high p_epic|e_config e_scene mag_engineer
w_rim|trad_digital|p_magitech|e_scene t_survival e_biology
w_sk|trad_digital|p_moderate p_epic|soc_language e_visual m_ruin e_narration
w_dia|trad_digital|p_dark p_epic|e_visual h_after m_divwar div_active
w_witch|trad_digital|p_dark p_low|m_monster t_other t_justice e_scene
w_bg|trad_digital|p_high p_epic|e_scene soc_identity t_cost
w_da|trad_digital|p_high p_epic|e_narration soc_faction t_knowledge h_ancient
w_ds|trad_digital trad_cross|p_dark p_epic|e_claims h_decline h_ruination t_memory t_decline
w_er|trad_digital trad_cross|p_dark p_cosmic|h_decline h_succession h_during e_narration
w_wow|trad_digital|p_high p_epic|e_visual soc_faction soc_culture
w_gw|trad_digital|p_high p_magitech|mag_engineer soc_multispecies soc_culture t_coexist
w_pill|trad_digital|p_moderate p_epic|e_divinity div_pantheon div_afterlife soc_temple t_faith
w_amal|trad_digital|p_high p_epic|h_ancient t_fate h_event
w_path|trad_digital|p_high p_epic|h_catastrophe g_divscar h_during mag_aptitude""".splitlines():
    w,trad,prof,features=line.split("|")
    link(w,"belongs_to_tradition",trad,"Comparative classification for research, not an exclusive category.","comparative_analysis")
    link(w,"illustrates_profile",prof,"Illustrative profile match; genre tags are not official labels.","comparative_analysis")
    link(w,"illustrates",features,"Transferable reading of the work; not a claimed implementation detail or source quotation.","comparative_analysis")
# Generic typed and causal connections, all proposed not universal.
relations="""g_land|shapes|g_elev g_coast g_watershed|Land shape defines physical boundary conditions.
g_elev|influences|g_river g_rainshadow g_climate g_route|Gradient and relief modify flow, climate, movement.
g_mountain|may_create|g_rainshadow g_cave g_hazard|Terrain and underlying processes alter local conditions.
g_rainshadow|influences|g_climate g_desert eco_crop|Leeward moisture reduction can change habitat and production.
g_watershed|contains_or_connects|g_river eco_water|Drainage connects upstream and downstream.
g_climate|influences|g_weather g_season g_biome eco_crop eco_livestock|Long-term conditions affect agriculture and habitat.
g_weather|modifies|eco_crop g_route g_hazard eco_stock|Local conditions change yield, travel and deterioration.
g_season|influences|eco_crop eco_livestock eco_fish soc_festival eco_stock|Seasonality governs labor, harvest, rituals and reserve needs.
g_soil|constrains|eco_crop eco_carry|Crop potential depends on fertility, climate and water.
g_river|supports|eco_water eco_fish g_route eco_settle|Rivers offer access, food and transit subject to conditions.
g_coast|supports|eco_fish g_harbor g_route|Coastal features enable fisheries and shipping.
g_harbor|supports|eco_trade eco_settle soc_market|Protected ports can concentrate exchange.
g_desert|increases_dependency_on|g_oasis eco_water eco_trade|Water scarcity and distance require adaptation.
g_forest|provides|eco_material eco_foodchain|Forest habitats have materials and biological resources.
g_grass|supports|eco_livestock eco_crop|Grasslands can support pasture or cultivation.
g_cave|constrains|eco_energy eco_water eco_species|Dark habitats require viable energy, water and air sources.
g_magicfield|modifies|g_weather g_biome mag_field|Anomalies operate only under declared cosmology.
g_divscar|records_or_is_interpreted_as|h_event h_claim|Physical anomaly may have a known or disputed cause.
g_hazard|can_trigger|h_disaster eco_migrate h_catastrophe|Disruption varies by severity and vulnerability.
g_route|enables|eco_trade eco_migrate mag_transfer soc_translation|Connected regions exchange goods, knowledge and people.
eco_energy|supports|eco_foodchain eco_species|Organisms require viable energy and nutrients.
eco_species|participates_in|eco_foodchain eco_food eco_domest|Body and life cycle shape material needs.
eco_foodchain|constrains|eco_carry eco_resilience|Sustainable systems depend on resource renewal.
eco_crop|produces|eco_food eco_surplus eco_menu|Agricultural output supports consumption and reserves.
eco_livestock|produces|eco_food eco_material eco_menu|Husbandry can supply food, materials and labor.
eco_fish|produces|eco_food eco_menu|Fisheries and gathering diversify food.
eco_water|supports|eco_crop eco_livestock eco_settle|Water access constrains production and population.
eco_stock|buffers|eco_famine eco_resilience|Reserves help bridge shortages subject to storage and access.
eco_surplus|supports|eco_trade soc_specialize soc_infra soc_craft|Surplus can enable specialization and public construction.
eco_trade|redistributes|eco_food eco_material mag_transfer|Exchange reduces or shifts scarcity, with cost and dependency.
eco_food|constrains|eco_carry eco_settle soc_military|Consumption requirements limit population and sustained campaigns.
eco_famine|may_trigger|eco_migrate soc_conflict soc_coop soc_revolt h_decline|Shortages produce varied political and social responses.
eco_migrate|changes|soc_culture soc_language soc_multispecies soc_identity|People carry and transform practices and affiliations.
eco_settle|requires|eco_water eco_food eco_carry eco_waste|Settlements must address core survival and persistence.
eco_material|constrains|soc_art h_site soc_infra mag_engineer|Availability and properties affect construction.
eco_waste|influences|eco_disease eco_water eco_settle|Sanitation changes living conditions.
eco_menu|expresses|soc_culture soc_festival soc_class m_feast|Cuisine can convey regional, social and ritual differences.
eco_domest|may_support|soc_specialize eco_trade eco_coop_placeholder|Biological or social partnership can support society.
eco_resilience|mitigates|eco_famine h_disaster|Diversified provision and reserves soften shocks.
soc_ancestry|may_influence|eco_food mag_inherit eco_species|Biology may change needs and physical traits but not moral character.
soc_ancestry|distinct_from|soc_culture soc_identity soc_person|Ancestry cannot determine culture, personhood recognition or personal identity.
soc_person|may_be_recognized_by|soc_law|Political recognition and actual agency are independent.
soc_culture|shapes|soc_language soc_art soc_festival soc_ritual eco_menu|Learned practices appear in daily life.
soc_identity|can_include|soc_culture soc_ancestry soc_faction soc_religion|Identity can span multiple overlapping affiliations.
soc_language|supports|soc_translation soc_archive mag_transfer|Communication is needed for exchange and preservation.
soc_religion|may_influence|soc_law soc_festival soc_temple soc_state|Beliefs can organize institutions independent of deity truth.
soc_faction|pursues|soc_diplomacy soc_conflict|Organized actors pursue interests through multiple means.
soc_state|regulates|soc_law eco_trade mag_regulate soc_infra|Polities establish institutions with contested authority.
soc_house|supports|soc_memory h_succession soc_craft|Kinship and care transmit inheritance and skills.
soc_guild|can_restrict_or_support|mag_access mag_transfer soc_craft|Institutions can train, exclude or license.
soc_temple|may_support|soc_archive eco_stock soc_ritual soc_coop|Religious institutions can provide services and memory.
soc_market|enables|eco_trade soc_translation|Shared exchanges encourage contact and trade.
soc_law|may_define|soc_class soc_servitude mag_regulate soc_person|Legal categories can grant or deny recognized rights.
soc_prejudice|may_justify|soc_servitude soc_conflict soc_law|False or contested stereotypes can legitimate oppression.
soc_servitude|can_provoke|soc_revolt soc_displacement soc_conflict|Coercion has consequences and resistance.
soc_diplomacy|can_resolve_or_reshape|soc_conflict soc_coop|Political negotiations change relationships.
soc_conflict|can_cause|h_event h_decline h_disaster soc_displacement|Conflict may reshape institutions and places.
soc_craft|transmits|mag_tech mag_transfer h_survive|Skill persists through apprenticeship and access.
soc_military|depends_on|eco_food g_route mag_access mag_tech soc_diplomacy|Contextual capability is organizational and logistical, not ancestry rank.
soc_art|expresses|soc_memory soc_culture div_domain|Symbols communicate lineage, belief and change.
soc_festival|transmits|soc_memory eco_menu h_myth|Ritual calendars encode identity and history.
soc_archive|preserves|h_evidence h_claim mag_transfer|Records retain evidence as well as bias.
soc_memory|produces|h_myth m_hero soc_prejudice|Collective memory may mythologize and distort.
soc_infra|supports|eco_settle eco_trade eco_waste|Infrastructure changes settlement capacity and resilience.
soc_multispecies|requires_consideration_of|eco_food soc_translation soc_law soc_infra|Different bodies require accommodation and fair institutions.
soc_translation|supports|mag_transfer soc_coop soc_diplomacy|Communication can reduce barriers and spread skills.
soc_specialize|may_increase|eco_surplus eco_trade t_inequality|Specialization brings productivity and dependencies.
soc_displacement|may_cause|eco_migrate soc_identity h_rebuild|People adapt after loss.
soc_coop|supports|eco_resilience soc_infra soc_multispecies|Shared efforts can increase viability.
soc_revolt|may_transform|soc_law soc_state soc_class|Resistance and reform can change power relations.
mag_source|enables|mag_ritual mag_artifact mag_element mag_divine mag_engineer|Mechanism and access must be specified for each effect.
mag_inherit|may_influence|mag_aptitude|Heritable traits may change aptitude, not learned competence.
mag_aptitude|interacts_with|mag_access mag_transfer mag_limit|Talent requires access, practice and compatible conditions.
mag_ritual|may_require|mag_cost g_season soc_ritual|Effects may depend on resources, calendar and procedure.
mag_artifact|has_provenance_in|h_relicnet h_site|Artifacts have origins, repair, custody and use.
mag_element|may_modify|g_weather eco_water g_hazard|Weather change alters systems within explicit domain limits.
mag_heal|may_modify|eco_disease eco_carry soc_class|Access and potency affect public health and inequality.
mag_growth|may_modify|eco_crop eco_foodchain eco_surplus|Growth changes yield and ecology only within stated costs.
mag_transport|may_modify|g_route eco_trade eco_settle|Transport alters settlement and trade friction.
mag_divine|may_depend_on|div_active div_covenant div_providence|Only if a deity or functional equivalent is real and grants effects.
mag_necro|interacts_with|div_afterlife soc_religion soc_law|Rules and ethics of death differ by cosmology.
mag_illusion|complicates|h_evidence h_claim|Perception change makes corroboration important.
mag_counter|constrains|mag_artifact mag_element mag_aptitude|Conditions, materials and doctrine may alter effectiveness.
mag_cost|constrains|mag_growth mag_heal mag_industry mag_transport|Power is bounded by resources and trade-offs.
mag_limit|constrains|mag_source mag_engineer mag_divine mag_element|Limits preserve coherence.
mag_regulate|influences|mag_access soc_guild soc_prejudice|Regulation may affect who can learn or act.
mag_field|varies_with|g_magicfield g_land|Magic distribution can be spatially structured.
mag_science|informs|mag_experiment mag_tech mag_engineer|Empirical inquiry can study actual magic.
mag_engineer|depends_on|mag_limit eco_material soc_craft|Reliable magical technology requires reproducible effects and manufacture.
mag_industry|depends_on|mag_engineer mag_cost soc_infra eco_trade|Scaling needs robust inputs and maintenance.
mag_transfer|may_change|mag_tech soc_culture mag_access h_diffuse|Shared techniques alter capability and institutions.
mag_experiment|may_trigger|h_event h_catastrophe h_loss|Experiments can succeed, fail or have side effects.
mag_tech|shapes|soc_military soc_infra eco_crop eco_stock|Capability differs across domains.
mag_access|influenced_by|soc_class soc_law soc_guild soc_culture|Social access differs from aptitude.
div_absent|compatible_with|soc_religion soc_temple div_false div_reform|Religions and beliefs can exist without real gods.
div_unknown|requires_separation_of|h_claim h_evidence div_miracle|Unresolved ontology must not be resolved by prose.
div_distant|may_have|div_domain div_afterlife soc_religion|Existence does not imply intervention.
div_active|may_influence|div_domain div_miracle div_covenant g_divscar|Actions depend on declared power.
div_local|may_influence|g_watershed g_forest m_sacred div_covenant|Local entities can have bounded jurisdictions.
div_false|may_influence|soc_religion soc_state soc_prejudice|False claims still have real social effects.
div_pantheon|contains|div_domain div_active div_distant|Pantheons can represent or contain different gods.
div_domain|may_influence|g_weather eco_crop eco_fish soc_law|Harvest, water or law domains can matter materially if agent is capable.
div_miracle|may_be_interpreted_as|h_claim m_mythise|Witnesses differ in explanations.
div_covenant|may_create|soc_ritual soc_temple mag_cost|Obligations may be social or metaphysical.
div_afterlife|shapes|mag_necro soc_ritual soc_memory|Beliefs or actual rules can influence culture.
div_reform|may_change|soc_religion soc_state soc_conflict|Religious change can reshape institutions.
div_sacredtime|links|g_season soc_festival soc_ritual|Calendar ties astronomy and culture.
div_providence|bounds|div_miracle div_active mag_divine|Intervention is limited by explicit cosmology.
h_creation|sets_context_for|g_land div_afterlife h_found|Actual origins or multiple myths set premises.
h_found|may_lead_to|h_expansion h_site soc_memory|Foundations establish places and inherited stories.
h_expansion|may_lead_to|h_floruit h_decline soc_multispecies|Expansion changes networks and tensions.
h_floruit|enables|h_site mag_tech soc_archive|Strong institutions can create durable material and knowledge records.
h_decline|may_lead_to|h_abandon h_loss h_rebuild|Decline is not necessarily uniform or terminal.
h_pre|may_transition_to|h_during h_survive|Warnings and choices precede disruption; not every threatened system collapses.
h_during|may_transition_to|h_after h_survive|Impacts and continuity are spatially variable.
h_after|may_transition_to|h_rebuild h_remote|Rebuilding and memory emerge with time.
h_rebuild|may_create|h_reuse soc_infra h_found|Reconstruction changes old and new sites.
h_remote|may_contain|h_ruination h_myth h_evidence|Old crises leave finds and interpretations.
h_cycle|may_repeat|h_catastrophe h_rebuild|Recurring forces drive repeated phases.
h_catastrophe|may_cause|h_during h_loss soc_displacement g_divscar|Different causes can disrupt systems.
h_ancient|may_build|h_site h_relicnet soc_infra|Civilizations construct for purpose, resources and institutions.
h_site|may_undergo|h_abandon h_reuse h_ruination|Sites have life cycles and multiple layers.
h_abandon|may_cause|h_ruination h_reuse h_evidence|Abandoned places leave traces and opportunities.
h_reuse|can_change|soc_art h_relicnet soc_memory|Reuse changes function, interpretation and custody.
h_ruination|leaves|h_evidence m_ruin|Decay preserves and destroys selectively.
h_evidence|supports_or_refutes|h_claim|Evidence can back or contradict assertions.
h_claim|may_transform_into|h_myth soc_memory|Retelling changes meaning without altering canonical event.
h_myth|may_express|t_fate t_power t_faith m_hero|Stories encode values, symbols and political purpose.
h_diffuse|may_transform|mag_tech soc_culture mag_access|Knowledge spreads and adapts.
h_succession|may_trigger|soc_diplomacy soc_conflict h_event|Inheritance produces contested or peaceful transitions.
h_disaster|may_change|eco_crop eco_water eco_migrate soc_infra|Disruptions propagate across physical and social networks.
h_loss|may_create|m_lost h_ruination t_decline|Lost expertise and maintenance render devices inaccessible.
h_survive|supports|h_rebuild soc_memory mag_transfer|Continuity is material and social.
h_archaeology|investigates|h_evidence h_site h_relicnet h_claim|Finds support interpretations rather than automatic knowledge.
h_relicnet|connects|m_relic h_event h_site|Provenance relates material object to makers, settings and time.
h_event|may_generate|h_evidence h_claim soc_memory|Events have consequences and witnesses.
m_dragon|may_embody|t_wonder t_survival t_other|Depending on ontology and framing, a dragon can be creature, person or symbol.
m_knight|explores|t_duty t_justice|Chivalric promises create choices.
m_quest|explores|t_wonder t_home t_cost|Travel can test values and reveal the world.
m_relic|reveals|h_relicnet t_memory|Significant objects have recoverable provenance.
m_ruin|reveals|h_site h_ruination t_decline|Ruins imply prior purpose and later history.
m_lost|explores|t_knowledge t_tradition|Missing expertise creates inquiry and dependency.
m_prophecy|explores|t_fate t_faith|Prediction interacts with belief and decision.
m_curse|explores|t_cost t_hubris|Conditions reveal limits and consequences.
m_bargain|explores|t_cost t_power|Terms carry obligations or risks.
m_taboo|explores|t_faith t_tradition t_justice|Social prohibitions reveal cultural values.
m_hero|expresses|h_myth t_memory|Hero narratives may be reinterpreted.
m_fallen|expresses|h_decline t_decline|Past systems fragment, persist and transform.
m_sacred|connects|div_local soc_temple g_divscar|Sacred geography links meaning and place.
m_monster|explores|t_other t_freedom|Othering can be examined without presuming danger is fabricated.
m_frontier|explores|t_inequality t_other t_home|Contact may produce exchange, displacement or conflict.
m_hidden|explores|t_wonder t_knowledge|Bounded uncertainty creates discovery.
m_pilgrim|connects|g_route soc_temple eco_trade|Pilgrimage ties faith to the material world.
m_guild|explores|t_knowledge t_inequality|Knowledge access changes opportunity.
m_heritage|explores|t_grief t_memory t_justice|Inherited actions and memory shape current obligations.
m_feast|expresses|t_home t_coexist eco_menu|Shared food can reveal care and identity.
m_renew|explores|t_decline t_tradition|Repair changes relationships with the past.
m_bridge|supports|soc_translation soc_coop t_coexist|Contact and mutual institutions can bridge boundaries.
m_mythise|connects|h_myth h_claim h_event|Retelling creates a layer distinct from event truth.
m_divwar|explores|t_power t_faith t_cost|Divine conflict can create layered consequences.
m_chosen|explores|t_fate t_duty|Champion role does not prove destiny.
e_config|configures|e_physics e_magic e_divinity e_theme e_history|Compile independent settings.
e_physics|feeds|e_biology e_econ e_visual e_ruins|Geography provides shared material inputs.
e_biology|feeds|e_econ e_culture e_visual|Organisms and needs affect settlements.
e_econ|feeds|e_history e_culture e_scene|Scarcity, abundance and routes create state.
e_culture|feeds|e_history e_theme e_visual e_claims|Culture creates institutions, interests and expression.
e_magic|feeds|e_physics e_econ e_culture e_history|Explicit supernatural overrides propagate changes.
e_divinity|feeds|e_physics e_culture e_claims e_history|Truth and belief enable separate consequences.
e_history|updates|e_graph e_ruins e_claims e_econ e_culture|Events produce persistent state changes.
e_ruins|feeds|e_visual e_narration e_scene|Material traces become discoveries.
e_claims|feeds|e_narration e_scene|Present lore according to observer and evidence.
e_theme|guides|e_scene e_culture e_config|Theme directs candidate selection rather than overriding facts.
e_scene|updates|e_graph e_claims|Valid choices change state and evidence.
e_visual|feeds|e_narration|Material culture informs depiction.
e_validation|checks|e_graph e_config e_history e_scene e_narration|Consistency, plausibility and presentation tests.
e_expand|uses|e_seed e_graph|Stable lazily generated detail.
e_seed|supports|e_graph e_tests|Repeatability and revisions enable evaluation.
e_library|guides|e_config e_theme e_tests|Research patterns are separate from generated facts.
e_tests|evaluates|e_validation e_scene e_physics|Measure validity, coherence and diversity."""
relations=relations.replace("eco_coop_placeholder","soc_coop")
for line in relations.splitlines():
    a,r,bs,why=line.split("|"); link(a,r,bs,why)
# Source-supported real-world baseline, not universal fantasy rules.
edge("g_rainshadow","influences_baseline","g_climate","Orographic precipitation can produce wetter windward and drier leeward areas.","scientific_baseline","s_rain","Earth-like atmosphere and topography")
edge("g_watershed","routes_water_to","g_river","Gravity-driven water movement connects catchments and stream networks.","scientific_baseline","s_water","Earth-like gravity and water cycle")
edge("g_climate","constrains_baseline","eco_crop","Agro-ecological suitability depends on climatic and soil requirements.","scientific_baseline","s_fao","Earth-like photosynthetic crops")
edge("g_soil","constrains_baseline","eco_crop","Soil suitability and input/management conditions affect crop production.","scientific_baseline","s_fao","Earth-like agriculture")
# Profile axes are proposed presets, classifications deliberately orthogonal.
profiles={
"p_grounded": {"magic_prevalence":0.05,"reliability":0.05,"scope":0.1,"wonder":0.45,"stakes":0.35,"darkness":0.3,"divine_visibility":0.05,"tech_integration":0.0},
"p_low":{"magic_prevalence":0.12,"reliability":0.25,"scope":0.25,"wonder":0.55,"stakes":0.45,"darkness":0.45,"divine_visibility":0.1,"tech_integration":0.05},
"p_moderate":{"magic_prevalence":0.35,"reliability":0.5,"scope":0.45,"wonder":0.6,"stakes":0.5,"darkness":0.4,"divine_visibility":0.25,"tech_integration":0.22},
"p_high":{"magic_prevalence":0.8,"reliability":0.7,"scope":0.7,"wonder":0.78,"stakes":0.55,"darkness":0.35,"divine_visibility":0.4,"tech_integration":0.75},
"p_epic":{"stakes":0.95,"wonder":0.8},"p_dark":{"darkness":0.9},"p_sword":{"stakes":0.35,"magic_prevalence":0.18,"darkness":0.6},"p_fairy":{"wonder":0.9,"reliability":0.15},"p_post":{"era_phase":"distant_aftermath"},"p_magitech":{"tech_integration":0.9,"reliability":0.85},"p_cozy":{"stakes":0.15,"darkness":0.1},"p_utopia":{"darkness":0.15,"cooperation_priority":0.9},"p_animal":{"personhood":"nonhuman_persons"},"p_portal":{"cosmology":"linked_worlds"},"p_satire":{"tone":"satirical"},"p_cosmic":{"scope":0.95,"wonder":0.9}}
for i,p in profiles.items(): nodes[i]["preset_defaults"]=p; nodes[i]["preset_note"]="Illustrative tunable defaults, not measurements or empirical probabilities; unset dimensions inherit base."
for line in """p_grounded|mag_none eco_crop eco_stock soc_craft m_knight|Grounded world relies on ordinary material institutions.
p_low|mag_rare mag_cost eco_trade mag_regulate|Rare magic can still drive political conflict.
p_moderate|mag_ritual mag_regulate soc_guild eco_crop|Unequal access creates formal or informal specialists.
p_high|mag_common mag_engineer eco_surplus mag_transport|Routine scalable magic can restructure material life.
p_epic|h_catastrophe t_duty h_ancient|Historical or cosmic stakes can exist with rare magic.
p_dark|t_power t_cost h_ruination m_heritage|Dark profile emphasizes consequences and atmosphere.
p_sword|m_quest m_ruin mag_rare t_wonder|Personal adventure can use deep history.
p_fairy|m_bargain m_taboo g_magicfield h_myth|Symbolic geography can follow declared story-law rather than Earth physics.
p_post|h_after h_rebuild h_loss h_survive|Cataclysm leaves scarcity, continuity and reuse.
p_magitech|mag_engineer mag_industry mag_science mag_cost|Repeatable anomalous processes reshape infrastructure.
p_cozy|m_feast eco_menu soc_coop m_renew|Daily life and maintenance can anchor stories.
p_utopia|soc_multispecies soc_coop soc_translation eco_resilience|Cooperation can emerge from distinct needs and institutions.
p_animal|eco_species soc_person soc_multispecies|Personhood and biology are separate.
p_portal|m_hidden mag_transport div_domain|World crossings require access rules and consequences.
p_satire|soc_law eco_waste soc_market t_inequality|Ordinary logistics and institutions generate meaningful satire.
p_cosmic|div_pantheon div_providence h_creation g_magicfield|Unusual metaphysics require bounded rules.""".splitlines():
    a,bs,why=line.split("|"); link(a,"prioritizes",bs,why,"proposed_preset")
# Theme-to-system links: rhetorical themes are not causal claims.
for line in """t_duty|soc_house soc_law m_knight
t_power|soc_state mag_regulate div_active
t_memory|h_myth soc_archive h_archaeology
t_decline|h_decline h_rebuild h_loss
t_hubris|mag_experiment h_catastrophe
t_fate|m_prophecy m_chosen
t_home|eco_settle soc_house m_feast
t_other|soc_person soc_prejudice soc_multispecies
t_freedom|soc_servitude soc_revolt soc_law
t_justice|soc_diplomacy soc_law h_claim
t_knowledge|mag_science soc_archive mag_transfer
t_tradition|soc_craft h_diffuse soc_festival
t_ecology|eco_foodchain eco_resilience g_watershed
t_faith|div_unknown div_miracle div_reform
t_cost|mag_cost mag_limit h_event
t_coexist|soc_coop soc_translation soc_multispecies
t_survival|eco_food eco_stock eco_water
t_wonder|m_hidden h_archaeology mag_source
t_grief|soc_memory h_myth h_evidence
t_inequality|mag_access soc_class soc_servitude""".splitlines():
    a,bs=line.split("|"); link(a,"can_be_expressed_through",bs,"Illustrative thematic design connection, not a necessary or universal relationship.")
# Add original, conditional examples of ancestry/skill/power rather than protected fantasy peoples.
block("original_example","""
x_river|River dwelling people|Original illustrative amphibious people; individual variation and multiple cultures.
x_hill|Hill dwelling people|Original illustrative people adapted to rocky uplands, not universally miners or soldiers.
x_human|Human communities|Example of broad physiology with culturally diverse affiliations and training.
x_tall|Tall long-limbed people|Original body plan with strength/reach advantages and greater food/space needs, conditional.
x_small|Small-bodied people|Original body plan with lower space needs and possible mobility advantages, conditional.
x_cistern|Rain reservoir cooperative|Original institution operating shared rain capture in a dry region.
x_oldgate|Ancient freight gate|Original structure originally used for transport; failed maintenance makes it a relic.
x_regent|Disputed divine regent|Original claimant to divine authority whose actual status can be true, false or unresolved.
x_flood|Failed weather covenant|Original historical event: intervention caused a regional change and later competing myths.
x_union|Interpeople engineering guild|Original culturally mixed organization teaching repeatable magical and mechanical systems.
""")
for line in """x_river|may_need|eco_water soc_infra|Water-dependent body and habitats need accessible settlement design.
x_river|can_participate_in|soc_multispecies x_union|Communities may join diverse institutions.
x_hill|may_use|g_mountain g_route|Adaptation may help travel but culture is not biologically determined.
x_hill|can_participate_in|x_union mag_science|Training and opportunity determine learned skills.
x_human|can_participate_in|soc_multispecies x_union mag_transfer|Human communities are internally varied.
x_tall|may_trade_off|eco_food soc_military|Conditional reach or strength advantage has logistics costs.
x_small|may_trade_off|soc_infra soc_military|Body size can change mobility and infrastructure access, not universal power.
x_cistern|depends_on|g_rainshadow eco_water soc_coop|Drought motivates shared infrastructure.
x_cistern|may_support|eco_crop soc_diplomacy eco_resilience|Shared water can increase resilience and mutual bargaining.
x_oldgate|illustrates|mag_transport h_site h_loss h_relicnet|Ancient transport technology has earlier function and maintenance chain.
x_oldgate|may_be_reused_by|x_union|Current engineers could repurpose old material if compatible.
x_regent|may_invoke|div_covenant div_false soc_law h_claim|Divine authority claim does not settle ontology.
x_flood|may_leave|g_divscar h_evidence h_myth|Disruption can leave environmental traces and contradictory interpretations.
x_union|may_share|mag_engineer mag_transfer soc_translation t_coexist|Mixed institution enables collaboration beyond heritage.""".splitlines():
    a,r,b,why=line.split("|"); link(a,r,b,why,"original_example")
add("s_odyssey","source","Cambridge Guide to Homer, The Odyssey: An Overview","Scholarly discussion of homecoming and sacred hospitality.",url="https://www.cambridge.org/core/books/abs/cambridge-guide-to-homer/odyssey-an-overview/87B5831A2781A4BC4F3C65737EAD93F9")
add("w_odyssey","reference_work","The Odyssey","Ancient Greek epic contrasting homecoming, travel, divine agency, cunning and hospitality.")
edge("w_odyssey","documented_by","s_odyssey","Scholarly overview.","source_reference","s_odyssey")
link("w_odyssey","belongs_to_tradition","trad_myth trad_saga","Ancient mythic epic; not a modern fantasy novel.","comparative_analysis")
link("w_odyssey","illustrates","m_quest div_active t_home t_wonder soc_house g_coast soc_law","Comparative reading of epic as an inspiration for conditional world patterns.","comparative_analysis")
for w in ("w_ds","w_dia","w_pan"): edge(w,"belongs_to_tradition","trad_gothic","Comparative association with gothic or dark-fantasy presentation.","comparative_analysis")
for a,b in [("g_rainshadow","s_rain"),("g_watershed","s_water"),("eco_crop","s_fao"),("e_tests","s_pcg"),("e_scene","s_pcg")]: edge(a,"grounded_in_reference",b,"Referenced baseline or technical method.","source_reference",b)
block("technology_axis","""
tech_food|Food production capability|Foraging, hunting, herding, cultivation, irrigation, preservation, intensive or enchanted agriculture; different combinations coexist.
tech_material|Materials capability|Stone, wood, textile, ceramic, bronze, iron, steel, glass, unusual or enchanted substances; distinguish craft knowledge, availability and manufacturing scale.
tech_energy|Energy capability|Human and animal labor, water, wind, fuel, geothermal, chemical energy or defined supernatural sources.
tech_transport|Transport capability|Footpaths, boats, pack animals, roads, sail, canals, rails, flight and gates; throughput and reliability matter.
tech_information|Information capability|Oral networks, writing, archives, copying, printing, signaling, magical communication; access and institutions matter.
tech_medicine|Medicine capability|Care, sanitation, observation, surgery, herbal therapies, effective magic and public provision; efficacy and access vary.
tech_construction|Engineering and construction capability|Homes, bridges, fortifications, irrigation, maintenance and mass construction using actual local capacities.
tech_arcane|Arcane capability|From unknowable anomalies to skilled rituals, reproducible devices and scaled infrastructure; not inevitable.
tech_diffusion|Innovation pathways|Discovery, material access, experimentation, contact, apprenticeship, standardization, infrastructure, diffusion, retention or loss.
tech_depend|Technological dependency|Skills, supply chains, power, institutions, information and maintenance must survive for a device to remain useful.
tech_age|Capability-defined historical age|Name for a regional or domain-specific threshold, not a universal linear ladder or civilization rank.
""")
block("technology_period","""
age_forage|Foraging and mobile lifeways|Hunting, gathering, fishing and portable tools; complex knowledge and culture possible.
age_agri|Agricultural and settlement expansion|Food production, storage, irrigation and new forms of collective labor; not a universal development.
age_metal|Metallurgical traditions|Specialized material transformation and trade; successive or concurrent materials with local advantages.
age_urban|Urban and institutional networks|Infrastructure, market specialization, recordkeeping, governance and public services.
age_mech|Mechanical and hydraulic elaboration|Mechanisms, powered mills, improved construction, precision craft and labor organization.
age_print|Information revolution|New systems for transmitting and multiplying information, creating shifts in authority.
age_arcane|Arcane craft specialization|Codified magic with apprenticeship, standards and controlled tools.
age_industrial|Mechanized or arcane industrialization|Repeatable energy supply and mass production with social and ecological consequences.
age_collapse|Technological disruption and salvage|Loss of supply, knowledge, infrastructure or institutions; different capabilities survive.
age_recovery|Recombination and recovery|Repaired, adapted or newly invented technologies in successor societies.
""")
for i in ("tech_food","tech_material","tech_energy","tech_transport","tech_information","tech_medicine","tech_construction","tech_arcane"):
    edge("mag_tech","has_domain",i,"Track capability portfolios independently rather than ranking peoples in one technology tier.")
    edge("tech_diffusion","may_change",i,"Innovation and transfer change capabilities only when necessary inputs and access exist.")
    edge(i,"may_depend_on","tech_depend","A capability depends on inputs, skills, infrastructure and organizations.")
for line in """tech_age|named_by|tech_food tech_material tech_energy tech_transport tech_information tech_medicine tech_construction tech_arcane|Regional capability thresholds justify named historical periods.
age_forage|emphasizes|tech_food tech_material eco_fish|Mobile or foraging communities have a diverse skilled resource strategy.
age_agri|emphasizes|tech_food eco_stock eco_surplus|New subsistence practices may alter population and reserve systems.
age_metal|emphasizes|tech_material soc_craft eco_trade|Metallurgy requires inputs and specialist knowledge.
age_urban|emphasizes|tech_construction tech_information soc_infra eco_waste|Urban institutions maintain large systems.
age_mech|emphasizes|tech_energy tech_construction soc_craft|Engineering can improve throughput.
age_print|emphasizes|tech_information soc_archive mag_transfer|Information access changes learning and authority.
age_arcane|emphasizes|tech_arcane mag_regulate soc_guild|Reliable magical craft brings access and institutional issues.
age_industrial|emphasizes|tech_energy tech_arcane tech_depend mag_industry|Mass production relies on system capacity.
age_collapse|emphasizes|h_loss tech_depend h_survive h_relicnet|Interconnected dependencies can break selectively.
age_recovery|emphasizes|h_rebuild h_reuse tech_diffusion|Recombination and adaptation can produce novel capability.
tech_diffusion|enabled_by|soc_translation mag_transfer soc_coop eco_trade|Contacts share techniques without assuming uniform adoption.
tech_depend|may_fail_during|h_catastrophe h_decline h_abandon|Dependencies can fail individually or systemically.
tech_food|may_change|eco_carry eco_crop eco_surplus|Food systems affect population and institutions.
tech_material|may_change|soc_art h_site soc_military|Materials influence construction and equipment.
tech_energy|may_change|mag_industry eco_resilience soc_specialize|Energy availability shifts production.
tech_transport|may_change|g_route eco_trade eco_migrate|Transport changes distance and network access.
tech_information|may_change|soc_archive soc_law h_myth|Record and communications technologies shift authority and memory.
tech_medicine|may_change|eco_disease eco_carry soc_class|Medicine and access affect population and inequality.
tech_construction|may_change|soc_infra h_site eco_waste|Engineering transforms the built and sanitary environment.
tech_arcane|may_change|mag_access mag_engineer mag_industry|Arcane capabilities distribute power and production.
tech_age|may_be_interpreted_through|h_claim soc_memory|A named age may be a later historical interpretation.""".splitlines():
    a,r,bs,why=line.split("|"); link(a,r,bs,why)
# Metadata and export.
assert all(e["from"] in nodes and e["to"] in nodes and ("source" not in e or e["source"] in nodes) for e in edges)
kinds=collections.Counter(n["kind"] for n in nodes.values())
relations_count=collections.Counter(e["relation"] for e in edges)
meta={"title":"Holistic Western Fantasy Research Knowledge Graph","version":"0.1.0","date":"2026-12-26","status":"curated research foundation; not an executable world generator or complete taxonomy","scope":"Reference works, proposed generic patterns, scientific baseline, original illustrative examples; no copied settings, game content, or source prose.","edge_basis_definitions":{"source_reference":"documents reference work","comparative_analysis":"interpretive classification or design lesson","scientific_baseline":"source-supported Earth-like relationship with stated condition","design_inference":"proposed causal/semantic relationship to test","proposed_preset":"tunable design choice, not an empirical weight","original_example":"fictional example for system design"},"counts":{"nodes":len(nodes),"edges":len(edges),"node_kinds":dict(kinds),"relation_types":dict(relations_count)}}
data={"metadata":meta,"nodes":list(nodes.values()),"edges":edges}
(P/"Fantasy Worldbuilding Knowledge Graph.json").write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n")
db=P/"Fantasy Worldbuilding Knowledge Graph.sqlite"
if db.exists(): db.unlink()
con=sqlite3.connect(db)
con.executescript("""
PRAGMA foreign_keys=ON;
CREATE TABLE metadata(key TEXT PRIMARY KEY, value_json TEXT NOT NULL);
CREATE TABLE nodes(id TEXT PRIMARY KEY, kind TEXT NOT NULL, label TEXT NOT NULL, description TEXT NOT NULL, properties_json TEXT NOT NULL);
CREATE TABLE edges(id TEXT PRIMARY KEY, source_id TEXT NOT NULL REFERENCES nodes(id), relation TEXT NOT NULL, target_id TEXT NOT NULL REFERENCES nodes(id), rationale TEXT NOT NULL, basis TEXT NOT NULL, evidence_source_id TEXT REFERENCES nodes(id), condition_text TEXT, UNIQUE(source_id, relation, target_id));
CREATE INDEX nodes_kind ON nodes(kind);
CREATE INDEX edges_out ON edges(source_id, relation);
CREATE INDEX edges_in ON edges(target_id, relation);
CREATE INDEX edges_basis ON edges(basis);
CREATE VIEW graph_edges AS SELECT e.id, s.label AS source, s.kind AS source_kind, e.relation, t.label AS target, t.kind AS target_kind, e.rationale, e.basis, e.condition_text, json_extract(ref.properties_json,'$.url') AS evidence_url FROM edges e JOIN nodes s ON s.id=e.source_id JOIN nodes t ON t.id=e.target_id LEFT JOIN nodes ref ON ref.id=e.evidence_source_id;
""")
con.executemany("INSERT INTO metadata VALUES (?,?)",[(k,json.dumps(v)) for k,v in meta.items()])
con.executemany("INSERT INTO nodes VALUES (?,?,?,?,?)",[(n["id"],n["kind"],n["label"],n["description"],json.dumps({k:v for k,v in n.items() if k not in ("id","kind","label","description")})) for n in nodes.values()])
con.executemany("INSERT INTO edges VALUES (?,?,?,?,?,?,?,?)",[(e["id"],e["from"],e["relation"],e["to"],e["rationale"],e["basis"],e.get("source"),e.get("condition")) for e in edges])
con.commit()
assert con.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
assert not con.execute("PRAGMA foreign_key_check").fetchall()
assert con.execute("SELECT count(*) FROM nodes").fetchone()[0]==len(nodes)
assert con.execute("SELECT count(*) FROM edges").fetchone()[0]==len(edges)
print(json.dumps(meta["counts"],indent=2))
print("Sample: magic and crop edges:",con.execute("select source,relation,target from graph_edges where source_kind='magic' and target_kind='ecology' limit 5").fetchall())
print("Isolated nodes:",con.execute("SELECT id FROM nodes WHERE id NOT IN (SELECT source_id FROM edges UNION SELECT target_id FROM edges)").fetchall())
con.close()
