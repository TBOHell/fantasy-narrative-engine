-- Individual read statements (not a migration). Bind the named parameters.
-- All statement inputs come from a validated project/revision selection.
-- Author tools may inspect truth and belief; audience projections must additionally
-- apply explicit disclosure policy. These queries do NOT implement inference.

-- 1. Resolve the currently accepted branch snapshot.
SELECT head_revision_id, release_id
FROM accepted_branch_head
WHERE project_id=:project_id AND branch_id=:branch_id;

-- 2. All explicit assertion roles incident to a selected subject.
-- A reified n-ary predicate is one assertion with all its roles; do not flatten
-- into independent truth claims. Claims are deliberately omitted here.
SELECT a.record_id AS assertion_id, a.definition_id AS predicate, a.polarity,
       a.scope_id,a.temporal_kind,a.time_domain_id,a.start_tick,a.end_tick,
       b.role_key,b.ordinal,b.target_record_id,b.scalar_json
FROM accepted_assertion a JOIN fact_role b
  ON b.project_id=a.project_id AND b.revision_id=a.revision_id AND b.fact_id=a.record_id
WHERE a.project_id=:project_id AND a.revision_id=:revision_id
  AND EXISTS (SELECT 1 FROM fact_role incident
    WHERE incident.project_id=a.project_id AND incident.revision_id=a.revision_id
      AND incident.fact_id=a.record_id AND incident.target_record_id=:record_id)
ORDER BY a.record_id,b.role_key,b.ordinal;

-- 3. Attributed accounts incident to the same subject (do not merge with #2).
SELECT a.record_id AS claim_id,a.definition_id AS predicate,a.polarity,
       a.scope_id,a.body_json,a.provenance_json,
       b.role_key,b.ordinal,b.target_record_id,b.scalar_json
FROM accepted_claim a JOIN fact_role b
  ON b.project_id=a.project_id AND b.revision_id=a.revision_id AND b.fact_id=a.record_id
WHERE a.project_id=:project_id AND a.revision_id=:revision_id
  AND EXISTS (SELECT 1 FROM fact_role incident
    WHERE incident.project_id=a.project_id AND incident.revision_id=a.revision_id
      AND incident.fact_id=a.record_id AND incident.target_record_id=:record_id)
ORDER BY a.record_id,b.role_key,b.ordinal;

-- 4. Explicit scope inheritance only, not geography, adjacency or routes.
-- Caller caps max_scopes_plus_one to a positive bounded integer and interprets
-- reaching the cap as incomplete; never infer no-law from an incomplete traversal.
WITH RECURSIVE ancestors(id) AS (
    SELECT record_id FROM record_snapshot
      WHERE project_id=:project_id AND revision_id=:revision_id AND record_id=:scope_id AND kind='scope'
    UNION
    SELECT l.to_record_id FROM ancestors a JOIN record_link l
      ON l.project_id=:project_id AND l.revision_id=:revision_id
      AND l.from_record_id=a.id AND l.link_kind='scope_parent'
    LIMIT :max_scopes_plus_one
)
SELECT id FROM ancestors ORDER BY id;

-- 5. Successful persisted operation receipt, used before any retry.
SELECT revision_id,parent_revision_id,authored_on_branch,proposal_id,release_id
FROM revision WHERE project_id=:project_id AND operation_id=:operation_id AND sealed=1;
