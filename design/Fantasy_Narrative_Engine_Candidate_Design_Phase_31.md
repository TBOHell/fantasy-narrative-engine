# Fantasy Narrative Engine — Candidate Design, Phase 31
Date: 2026-12-27
Status: for user review; no implementation or simulation. This is the proposed current design summary, not an approved permanent architecture. Prior Phase 25 candidate and cumulative research are preserved unchanged as historical versions.

## 1. Product objective
An independent fantasy-world composer that can construct any supported combination of original realms, mythology, inhabitants, relationships, histories, levels of magic and technology, social institutions, and extraordinary premises. Its world can support optional narrative experiences or exist with no plot, protagonist, inhabitants or detailed civilization. It may invoke the user's existing realistic human civilization generator only for requested, compatible material detail and after its actual supported interface is understood. The scope is deliberately extensible; no finite system is assumed to support every conceivable fiction at launch.

The first useful artifact proposed is a persistent, readable, editable world brief plus an optional narrative view. Completion is relative to the author's chosen scope, not total coverage. The eventual engine can support atlases, chronologies, game-oriented exports and creative narratives, but should not require all those capabilities initially.

## 2. Established direction from user
- Develop deep fantasy/worldbuilding theory before implementation; no new simulations at this stage.
- Include old myths, historical cultures, literature, films, fantasy games, and nontraditional/cross-cultural approaches, maintaining differences between traditions.
- Support low/high and diverse hybrid levels, independent geography, weather, food, species/culture, religion, power, magic, science, technology and historical ages.
- Support worlds before, during, after or without apocalypse; gods present, absent, hidden, inactive, believed or unknown; ancient remnants and impossible spectacle, without mandatory explanations.
- Use graph relationships and randomization while allowing intentional conventional forms, surprising forms, quiet periods and worlds without a central narrative.
- Work independently of the existing civilization generator.

## 3. Proposed conceptual responsibilities (same seven as Phase 25)
| Responsibility | Concise contract |
|---|---|
| Research catalog | Preserve sources, motifs, interpretations, comparisons and confidence. Do not turn media observations into world facts. |
| Composition library | Versioned types, relationships, premises, world patterns and narrative devices. |
| Composer | Resolve request, scope, authority, applicable choices and bounded effects; manual/guided/delegated modes. |
| Canon/world model | Accepted scoped assertions, realms, entities, events, claims, knowledge and mystery reservations. |
| Validation and revision | Scoped compatibility, explicit exceptions, staged change sets, revalidation, protected facts and branch history. |
| Presentation | World briefs, narrative views and other optional artifacts; disclosure and canon authority distinct. |
| Optional elaborator interface | Scoped compatible local detail requests, reviewed proposals; no mandatory external service. |

Four logical linked graphs distinguish research evidence, reusable composition definitions, accepted fictional world, and narrative/knowledge. Physical storage, language, deployment, user interface, whether to use AI for generation, and integration protocol remain open. The seven responsibilities do not imply separate processes or services.

## 4. Proposed core rules
1. A motif or pattern is not a universal rule about the world. Bind suitable roles, check eligibility, stage effects and validate with the relevant scope and authority.
2. World laws are selected premises, not a globally enforced Earth model. A huge cavern, floating continent or invulnerable being can simply be an accepted fact. Only a clear inconsistency with actual world commitments is a contradiction. Scoped exceptions may explicitly override suitable defaults; do not invent them to bypass locks.
3. Reality, testimony, narrative presentation, mystery, applicability, chronological scope and authoring state are distinct. Unknown is not false; protected unknown is not hidden truth. Fictional beliefs do not establish their objects.
4. Randomization is conditional on the request. Requirements, exclusions, locks, preferences, zero weight, and reservations are distinct. Candidate exhaustion is not proof of impossibility. A valid optional omission is a success.
5. Mythic scale, magic access, power, technological capability, agency and participation are independent. Existence of a powerful being does not imply conflict. Uneven power does not require balance.
6. Narrative devices offer experiences, not a compulsory arc. Present, select, hide, reveal, reflect, deepen, advance, vary, pause, conclude or leave alone. The creator can select genre fidelity or shift; no compulsory twist, payoff, antagonist or sequel.
7. Stories can use the same world canon but have different perspectives and outcomes. Alternative outcomes are proposals or branches unless accepted; different views are not different timelines.
8. Canon additions and revisions are staged within scope. A bounded delegation may permit bulk acceptance; read-only views cannot write facts. Changed proposals revalidate against current branch. Changes to labels do not change identities, and graph connections alone are not revision dependencies.
9. The system should preserve extraordinary premises even when an initial validator cannot reason about all consequences. Disclose unchecked semantics, do not claim universal validation or generally solved paradox.
10. Use selected material detail only where applicable. Culture, biological ancestry, magic practice, community identity and social relations should not collapse into a universal racial template.
11. Allow a world/plot/history to stop. Report actual unmet requirements separately from intentional open space.
12. Retain actual accepted results, provenance and relevant versions; no unsupported promise of reproduction by seed alone.

## 5. Author workflow proposal
Start from a brief, a premise, a selected feature, a profile, or random request. Generate or edit a coherent draft scoped to the purpose. Review the brief as a creative document and accept all or selected proposals, or vary a region/thread while protecting selected facts. Offer advanced settings, relationships, rule details and provenance only when useful. Read-only, manual and delegated creation all remain legitimate. Optional story, local elaboration, branch, rest and export/reopen should not require a full world rebuild.

The author may choose constraints in plain language rather than completing a long form. A world can be meaningful with little information. Ask where an ambiguous decision materially changes canon or an important hard requirement; otherwise follow the selected creative permissions. Explicitly identify when a story is only an alternate or a claim. This workflow is a product behavior proposal, not a mandated GUI.

## 6. Minimal expression contract
- World project and version, realm and scoped law, entity and typed relationship, event/temporal order, assertion and claim, mystery/reservation, composition constraint, pattern/device version, proposed change set, narrative view, optional elaboration envelope.
- Pattern roles: required/optional, existing/proposed, typed, scope; predicates and qualifiers; eligibility conditions; optional preferences; bounded intended effects; dependencies and provenance; outcomes including deliberate no-action, unresolved, conflict or exhausted.
- Accepted changes apply atomically per coherent accepted set. Validate referenced facts, absence conditions, locks, law scopes and proposal currency. Keep a branch or alternate without changing the original.
- Initial law reasoning: explicit scope and time, protected law and designated overrides, ordinary local intervals and partial ordering, opaque deliberate exceptions. No universal solver or continuous simulation.
- Weighted choice may operate on eligible pools and families with explicit policy; deterministic selection method and default distribution remain implementation choices. No sample-based performance is claimed.

## 7. Proposed first acceptance milestone (not executed)
The independent tool should create and reopen a bounded world brief, add or decline optional details, show an authored alternative, and preserve identity/locks in a local variation. A quiet story can be created, held or concluded without a forced antagonist. It should demonstrate a traditional adventure, a peaceful extraordinary setting, actual catastrophe if chosen, godless religion, an unresolved ruin, impossible topology and scope-aware contradiction handling. A read-only view must not write canon. An optional elaboration interface can remain a contract without a live adapter. Use the 24 fixtures in Phase 31, selected according to scope. These are proposed tests; no actual run, prototype or acceptance is claimed.

Later gates, if authorized:
1. Inspect intended development environment and determine a minimal semantic representation and persistence strategy.
2. Establish hand-authored fixture representations, then implement bounded composition and validation.
3. Demonstrate local staged change/reopen/branch and narrative views.
4. Develop practical randomizer and qualitative human review, then expand the library and presentation formats.
5. Inspect existing civilization generator before choosing integration or implementing adapter.

No order here commits a specific repository, database engine, codebase, model provider or GUI. Real-world civilizational simulation is separate from this initial target.

## 8. Status and user decision
The four P0 professional review concerns have written proposed responses: pattern grammar, canon/revision, optional narrative devices, and initial artifact/workflow. They are not verified software capabilities. Phase 31's coverage checklist, issue register and static fixtures record the remaining limitations. Further broad research should be targeted to a specific gap.

The one decision now required: whether to approve this proposed independent world-brief composer and optional narrative target as the basis for a bounded development specification, or alter the target. Approval would authorize the next specification stage, not automatically authorize code, simulation or integration. If the user wants further research only, continue on selected unresolved questions.

Research base: Holistic Fantasy Worldbuilding Master Research through Phase 31; Professional Design Review; historical Phase 25 Candidate Specification; Phase 26 narrative-device taxonomy. New targeted source references and detailed limitations are in Phases 27–31 Fantasy Narrative Composition Contracts. All fictional illustrations are original hand-authored fixtures. No user-approved architecture beyond their established direction is asserted.
