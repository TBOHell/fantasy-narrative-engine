-- Fantasy Narrative Engine: schema candidate 0.1. Fresh databases ONLY.
-- Run on a trusted connection outside a transaction. Never against the archived research DB.
PRAGMA foreign_keys = ON;
PRAGMA recursive_triggers = ON;
BEGIN IMMEDIATE;

CREATE TABLE schema_migration (
    version INTEGER PRIMARY KEY, name TEXT NOT NULL, applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
) STRICT;
INSERT INTO schema_migration(version,name) VALUES (1,'initial_graph_repository');

-- Evidence (research) is a separate namespace. A source never makes a fictional fact true.
CREATE TABLE evidence_node (
    evidence_id TEXT NOT NULL, version INTEGER NOT NULL CHECK(version > 0),
    kind TEXT NOT NULL CHECK(kind IN ('source','observation','motif','interpretation')),
    label TEXT NOT NULL, body_json TEXT NOT NULL CHECK(json_valid(body_json) AND json_type(body_json)='object'),
    PRIMARY KEY(evidence_id,version)
) STRICT;
CREATE TABLE evidence_edge (
    edge_id TEXT NOT NULL, version INTEGER NOT NULL CHECK(version > 0),
    from_id TEXT NOT NULL, from_version INTEGER NOT NULL,
    predicate TEXT NOT NULL, to_id TEXT NOT NULL, to_version INTEGER NOT NULL,
    PRIMARY KEY(edge_id,version),
    FOREIGN KEY(from_id,from_version) REFERENCES evidence_node(evidence_id,version),
    FOREIGN KEY(to_id,to_version) REFERENCES evidence_node(evidence_id,version)
) STRICT;

-- Releases freeze all definitions together. A later release can reuse the stable
-- definition_id with new semantics; an old revision continues to pin its old release.
CREATE TABLE catalog_release (
    release_id TEXT PRIMARY KEY, label TEXT NOT NULL, sealed INTEGER NOT NULL DEFAULT 0 CHECK(sealed IN (0,1))
) STRICT;
CREATE TABLE definition (
    release_id TEXT NOT NULL REFERENCES catalog_release(release_id),
    definition_id TEXT NOT NULL, version INTEGER NOT NULL CHECK(version > 0),
    kind TEXT NOT NULL CHECK(kind IN ('type','predicate','pattern','profile','device')),
    body_json TEXT NOT NULL CHECK(json_valid(body_json) AND json_type(body_json)='object'),
    PRIMARY KEY(release_id,definition_id),
    UNIQUE(release_id,definition_id,kind)
) STRICT;
CREATE TABLE predicate_role (
    release_id TEXT NOT NULL, predicate_id TEXT NOT NULL,
    predicate_kind TEXT NOT NULL DEFAULT 'predicate' CHECK(predicate_kind='predicate'),
    role_key TEXT NOT NULL,
    value_mode TEXT NOT NULL CHECK(value_mode IN ('record','scalar')),
    -- Optional coarse kind filter; detailed type/semantic rules are in the definition.
    target_kind TEXT CHECK(target_kind IN ('world','realm','entity','scope','time_domain','assertion','claim','law','exception','event','constraint','reservation','thread')),
    min_count INTEGER NOT NULL CHECK(min_count >= 0),
    max_count INTEGER NOT NULL CHECK(max_count >= min_count AND max_count > 0),
    CHECK(value_mode='record' OR target_kind IS NULL),
    PRIMARY KEY(release_id,predicate_id,role_key),
    FOREIGN KEY(release_id,predicate_id,predicate_kind) REFERENCES definition(release_id,definition_id,kind)
) STRICT;
CREATE TABLE definition_evidence (
    release_id TEXT NOT NULL, definition_id TEXT NOT NULL,
    evidence_id TEXT NOT NULL, evidence_version INTEGER NOT NULL,
    PRIMARY KEY(release_id,definition_id,evidence_id,evidence_version),
    FOREIGN KEY(release_id,definition_id) REFERENCES definition(release_id,definition_id),
    FOREIGN KEY(evidence_id,evidence_version) REFERENCES evidence_node(evidence_id,version)
) STRICT;

-- Canon. IDs are opaque stable strings, scoped by project. Branches are editorial,
-- not in-world dimensions. Each revision is a complete immutable snapshot in v0.
CREATE TABLE project (
    project_id TEXT PRIMARY KEY, label TEXT NOT NULL
) STRICT;
CREATE TABLE branch (
    project_id TEXT NOT NULL REFERENCES project(project_id),
    branch_id TEXT NOT NULL, label TEXT NOT NULL,
    head_revision_id TEXT,
    PRIMARY KEY(project_id,branch_id),
    FOREIGN KEY(project_id,head_revision_id) REFERENCES revision(project_id,revision_id)
) STRICT;
CREATE TABLE proposal (
    project_id TEXT NOT NULL, proposal_id TEXT NOT NULL, branch_id TEXT NOT NULL,
    base_revision_id TEXT NOT NULL,
    release_id TEXT NOT NULL REFERENCES catalog_release(release_id),
    outcome TEXT NOT NULL CHECK(outcome IN ('ready','partial','no_op','unresolved','conflict','budget_exhausted','cancelled')),
    request_json TEXT NOT NULL CHECK(json_valid(request_json) AND json_type(request_json)='object'),
    effects_json TEXT NOT NULL CHECK(json_valid(effects_json) AND json_type(effects_json)='array'),
    findings_json TEXT NOT NULL CHECK(json_valid(findings_json) AND json_type(findings_json)='array'),
    trace_json TEXT NOT NULL CHECK(json_valid(trace_json) AND json_type(trace_json)='object'),
    PRIMARY KEY(project_id,proposal_id),
    FOREIGN KEY(project_id,branch_id) REFERENCES branch(project_id,branch_id),
    FOREIGN KEY(project_id,base_revision_id) REFERENCES revision(project_id,revision_id)
) STRICT;
CREATE TABLE revision (
    project_id TEXT NOT NULL, revision_id TEXT NOT NULL, authored_on_branch TEXT NOT NULL,
    parent_revision_id TEXT, release_id TEXT NOT NULL REFERENCES catalog_release(release_id),
    operation_id TEXT NOT NULL, proposal_id TEXT,
    -- An audit reference, NOT proof of authorization on its own.
    authorization_ref TEXT NOT NULL CHECK(length(authorization_ref)>0),
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    sealed INTEGER NOT NULL DEFAULT 0 CHECK(sealed IN (0,1)),
    PRIMARY KEY(project_id,revision_id),
    UNIQUE(project_id,revision_id,release_id),
    UNIQUE(project_id,operation_id),
    UNIQUE(project_id,proposal_id),
    CHECK((parent_revision_id IS NULL AND proposal_id IS NULL) OR (parent_revision_id IS NOT NULL AND proposal_id IS NOT NULL)),
    FOREIGN KEY(project_id,authored_on_branch) REFERENCES branch(project_id,branch_id),
    FOREIGN KEY(project_id,parent_revision_id) REFERENCES revision(project_id,revision_id),
    FOREIGN KEY(project_id,proposal_id) REFERENCES proposal(project_id,proposal_id)
) STRICT;
CREATE UNIQUE INDEX one_genesis_per_project ON revision(project_id) WHERE parent_revision_id IS NULL;
CREATE TABLE record_identity (
    project_id TEXT NOT NULL REFERENCES project(project_id), record_id TEXT NOT NULL,
    kind TEXT NOT NULL CHECK(kind IN ('world','realm','entity','scope','time_domain','assertion','claim','law','exception','event','constraint','reservation','thread')),
    PRIMARY KEY(project_id,record_id),
    UNIQUE(project_id,record_id,kind)
) STRICT;
CREATE TABLE record_snapshot (
    project_id TEXT NOT NULL, revision_id TEXT NOT NULL, record_id TEXT NOT NULL,
    kind TEXT NOT NULL, release_id TEXT NOT NULL, definition_id TEXT NOT NULL,
    definition_kind TEXT NOT NULL CHECK(definition_kind IN ('type','predicate')),
    label TEXT,
    -- Claims and assertions can have either polarity, but only assertions establish canon.
    polarity TEXT CHECK(polarity IN ('positive','negative')),
    scope_id TEXT, scope_kind TEXT GENERATED ALWAYS AS ('scope') STORED,
    time_domain_id TEXT, time_domain_kind TEXT GENERATED ALWAYS AS ('time_domain') STORED,
    temporal_kind TEXT NOT NULL DEFAULT 'unspecified' CHECK(temporal_kind IN ('unspecified','timeless','point','interval','relative')),
    start_tick INTEGER, end_tick INTEGER,
    -- No generic arbitrary executable expressions. Payload must be validated against the pinned definition.
    body_json TEXT NOT NULL DEFAULT '{}' CHECK(json_valid(body_json) AND json_type(body_json)='object'),
    provenance_json TEXT NOT NULL CHECK(json_valid(provenance_json) AND json_type(provenance_json)='object'),
    PRIMARY KEY(project_id,revision_id,record_id),
    UNIQUE(project_id,revision_id,record_id,kind),
    UNIQUE(project_id,revision_id,record_id,release_id,definition_id),
    FOREIGN KEY(project_id,record_id,kind) REFERENCES record_identity(project_id,record_id,kind),
    FOREIGN KEY(project_id,revision_id,release_id) REFERENCES revision(project_id,revision_id,release_id),
    FOREIGN KEY(release_id,definition_id,definition_kind) REFERENCES definition(release_id,definition_id,kind),
    FOREIGN KEY(project_id,revision_id,scope_id,scope_kind) REFERENCES record_snapshot(project_id,revision_id,record_id,kind) DEFERRABLE INITIALLY DEFERRED,
    FOREIGN KEY(project_id,revision_id,time_domain_id,time_domain_kind) REFERENCES record_snapshot(project_id,revision_id,record_id,kind) DEFERRABLE INITIALLY DEFERRED,
    CHECK((kind IN ('assertion','claim') AND definition_kind='predicate' AND polarity IS NOT NULL AND scope_id IS NOT NULL)
        OR (kind NOT IN ('assertion','claim') AND definition_kind='type' AND polarity IS NULL)),
    CHECK((temporal_kind IN ('unspecified','timeless') AND time_domain_id IS NULL AND start_tick IS NULL AND end_tick IS NULL)
        OR (temporal_kind='point' AND time_domain_id IS NOT NULL AND start_tick IS NOT NULL AND end_tick IS NULL)
        OR (temporal_kind='interval' AND time_domain_id IS NOT NULL AND (start_tick IS NOT NULL OR end_tick IS NOT NULL)
            AND (start_tick IS NULL OR end_tick IS NULL OR start_tick < end_tick))
        OR (temporal_kind='relative' AND time_domain_id IS NOT NULL AND start_tick IS NULL AND end_tick IS NULL))
) STRICT;
CREATE INDEX snapshot_by_kind ON record_snapshot(project_id,revision_id,kind,definition_id);
CREATE INDEX snapshot_by_scope ON record_snapshot(project_id,revision_id,scope_id,kind);
CREATE INDEX snapshot_by_time ON record_snapshot(project_id,revision_id,time_domain_id,start_tick,end_tick);

-- Reified fact/claim records carry n-ary roles. Role ordinals are stable ordering,
-- not inferred significance. A JSON scalar is a value, not secretly a foreign key.
CREATE TABLE fact_role (
    project_id TEXT NOT NULL, revision_id TEXT NOT NULL, fact_id TEXT NOT NULL,
    release_id TEXT NOT NULL, predicate_id TEXT NOT NULL, role_key TEXT NOT NULL,
    ordinal INTEGER NOT NULL CHECK(ordinal>=0),
    target_record_id TEXT, scalar_json TEXT,
    PRIMARY KEY(project_id,revision_id,fact_id,role_key,ordinal),
    FOREIGN KEY(project_id,revision_id,fact_id,release_id,predicate_id)
        REFERENCES record_snapshot(project_id,revision_id,record_id,release_id,definition_id),
    FOREIGN KEY(release_id,predicate_id,role_key) REFERENCES predicate_role(release_id,predicate_id,role_key),
    FOREIGN KEY(project_id,revision_id,target_record_id) REFERENCES record_snapshot(project_id,revision_id,record_id),
    CHECK((target_record_id IS NOT NULL AND scalar_json IS NULL)
        OR (target_record_id IS NULL AND scalar_json IS NOT NULL AND json_valid(scalar_json)
            AND json_type(scalar_json) IN ('text','integer','real','true','false')))
) STRICT;
CREATE INDEX role_by_target ON fact_role(project_id,revision_id,target_record_id,fact_id);

-- Structural links are NOT automatically assertions of world truth.
-- e.g. scope_parent is declared inheritance, adjacency and routes are predicates.
CREATE TABLE record_link (
    project_id TEXT NOT NULL, revision_id TEXT NOT NULL,
    from_record_id TEXT NOT NULL, link_kind TEXT NOT NULL CHECK(link_kind IN
        ('scope_parent','scope_anchor','claimant','support','participant','affects','precedes','overrides','targets','derived_from')),
    to_record_id TEXT NOT NULL,
    PRIMARY KEY(project_id,revision_id,from_record_id,link_kind,to_record_id),
    FOREIGN KEY(project_id,revision_id,from_record_id) REFERENCES record_snapshot(project_id,revision_id,record_id),
    FOREIGN KEY(project_id,revision_id,to_record_id) REFERENCES record_snapshot(project_id,revision_id,record_id),
    CHECK(from_record_id <> to_record_id)
) STRICT;
CREATE INDEX link_by_target ON record_link(project_id,revision_id,to_record_id,link_kind,from_record_id);

-- Narrative artifacts reference the exact accepted revision. They are output records,
-- not a second authoritative version of the world. A projection is written once as a unit.
CREATE TABLE narrative_view (
    project_id TEXT NOT NULL, view_id TEXT NOT NULL, revision_id TEXT NOT NULL,
    audience TEXT NOT NULL, policy_json TEXT NOT NULL CHECK(json_valid(policy_json) AND json_type(policy_json)='object'),
    artifact_json TEXT NOT NULL CHECK(json_valid(artifact_json) AND json_type(artifact_json)='object'),
    sealed INTEGER NOT NULL DEFAULT 0 CHECK(sealed IN (0,1)),
    PRIMARY KEY(project_id,view_id),
    UNIQUE(project_id,view_id,revision_id),
    FOREIGN KEY(project_id,revision_id) REFERENCES revision(project_id,revision_id)
) STRICT;
CREATE TABLE view_item (
    project_id TEXT NOT NULL, view_id TEXT NOT NULL, revision_id TEXT NOT NULL,
    ordinal INTEGER NOT NULL CHECK(ordinal>=0), record_id TEXT NOT NULL,
    presentation_mode TEXT NOT NULL CHECK(presentation_mode IN ('fact','attributed_claim','reference')),
    PRIMARY KEY(project_id,view_id,ordinal),
    FOREIGN KEY(project_id,view_id,revision_id) REFERENCES narrative_view(project_id,view_id,revision_id),
    FOREIGN KEY(project_id,revision_id,record_id) REFERENCES record_snapshot(project_id,revision_id,record_id)
) STRICT;

-- Release / revision / view sealing and head movement.
CREATE TRIGGER release_insert_open BEFORE INSERT ON catalog_release WHEN NEW.sealed<>0
BEGIN SELECT RAISE(ABORT,'release must start open'); END;
CREATE TRIGGER release_seal_only BEFORE UPDATE ON catalog_release
WHEN NOT (OLD.sealed=0 AND NEW.sealed=1 AND NEW.release_id=OLD.release_id AND NEW.label=OLD.label)
BEGIN SELECT RAISE(ABORT,'release immutable except seal'); END;

CREATE TRIGGER branch_insert_sealed BEFORE INSERT ON branch
WHEN NEW.head_revision_id IS NOT NULL AND NOT EXISTS (
    SELECT 1 FROM revision WHERE project_id=NEW.project_id AND revision_id=NEW.head_revision_id AND sealed=1)
BEGIN SELECT RAISE(ABORT,'branch fork requires sealed revision'); END;
CREATE TRIGGER branch_head_advance BEFORE UPDATE ON branch
WHEN NOT (NEW.project_id=OLD.project_id AND NEW.branch_id=OLD.branch_id AND NEW.label=OLD.label
    AND NEW.head_revision_id IS NOT NULL AND EXISTS (
    SELECT 1 FROM revision r WHERE r.project_id=OLD.project_id AND r.revision_id=NEW.head_revision_id
        AND r.authored_on_branch=OLD.branch_id AND r.sealed=1 AND r.parent_revision_id IS OLD.head_revision_id))
BEGIN SELECT RAISE(ABORT,'head must advance to sealed direct child'); END;

CREATE TRIGGER proposal_valid_base BEFORE INSERT ON proposal
WHEN NOT EXISTS (SELECT 1 FROM revision WHERE project_id=NEW.project_id AND revision_id=NEW.base_revision_id AND sealed=1)
    OR NOT EXISTS (SELECT 1 FROM catalog_release WHERE release_id=NEW.release_id AND sealed=1)
BEGIN SELECT RAISE(ABORT,'proposal requires sealed base and catalog'); END;

CREATE TRIGGER revision_valid_start BEFORE INSERT ON revision
WHEN NEW.sealed<>0
    OR NOT EXISTS (SELECT 1 FROM catalog_release WHERE release_id=NEW.release_id AND sealed=1)
    OR NOT EXISTS (SELECT 1 FROM branch WHERE project_id=NEW.project_id AND branch_id=NEW.authored_on_branch AND head_revision_id IS NEW.parent_revision_id)
    OR (NEW.parent_revision_id IS NOT NULL AND NOT EXISTS (
        SELECT 1 FROM proposal p WHERE p.project_id=NEW.project_id AND p.proposal_id=NEW.proposal_id
          AND p.branch_id=NEW.authored_on_branch AND p.base_revision_id=NEW.parent_revision_id
          AND p.release_id=NEW.release_id AND p.outcome='ready'))
BEGIN SELECT RAISE(ABORT,'invalid or stale revision start'); END;
CREATE TRIGGER revision_seal_only BEFORE UPDATE ON revision
WHEN NOT (OLD.sealed=0 AND NEW.sealed=1 AND NEW.project_id=OLD.project_id AND NEW.revision_id=OLD.revision_id
    AND NEW.authored_on_branch=OLD.authored_on_branch AND NEW.parent_revision_id IS OLD.parent_revision_id
    AND NEW.release_id=OLD.release_id AND NEW.operation_id=OLD.operation_id
    AND NEW.proposal_id IS OLD.proposal_id AND NEW.authorization_ref=OLD.authorization_ref AND NEW.created_at=OLD.created_at)
BEGIN SELECT RAISE(ABORT,'revision immutable except seal'); END;

-- Explicit cardinality checks at sealing, including missing mandatory roles.
CREATE TRIGGER revision_require_roles BEFORE UPDATE OF sealed ON revision
WHEN NEW.sealed=1 AND EXISTS (
    SELECT 1 FROM record_snapshot f JOIN predicate_role d
        ON d.release_id=f.release_id AND d.predicate_id=f.definition_id
    WHERE f.project_id=NEW.project_id AND f.revision_id=NEW.revision_id AND f.kind IN ('assertion','claim')
      AND (SELECT count(*) FROM fact_role b WHERE b.project_id=f.project_id AND b.revision_id=f.revision_id
           AND b.fact_id=f.record_id AND b.role_key=d.role_key) NOT BETWEEN d.min_count AND d.max_count)
BEGIN SELECT RAISE(ABORT,'role cardinality violation'); END;

CREATE TRIGGER fact_role_mode BEFORE INSERT ON fact_role
WHEN NOT EXISTS (
    SELECT 1 FROM predicate_role d JOIN record_snapshot f ON
        f.project_id=NEW.project_id AND f.revision_id=NEW.revision_id AND f.record_id=NEW.fact_id
    WHERE d.release_id=NEW.release_id AND d.predicate_id=NEW.predicate_id AND d.role_key=NEW.role_key
        AND f.kind IN ('assertion','claim')
        AND ((d.value_mode='scalar' AND NEW.scalar_json IS NOT NULL)
            OR (d.value_mode='record' AND NEW.target_record_id IS NOT NULL AND EXISTS (
              SELECT 1 FROM record_snapshot r WHERE r.project_id=NEW.project_id AND r.revision_id=NEW.revision_id
                  AND r.record_id=NEW.target_record_id AND (d.target_kind IS NULL OR r.kind=d.target_kind)))))
BEGIN SELECT RAISE(ABORT,'invalid role binding'); END;

CREATE TRIGGER scope_link_types BEFORE INSERT ON record_link
WHEN NEW.link_kind='scope_parent' AND (
    NOT EXISTS (SELECT 1 FROM record_snapshot WHERE project_id=NEW.project_id AND revision_id=NEW.revision_id AND record_id=NEW.from_record_id AND kind='scope')
    OR NOT EXISTS (SELECT 1 FROM record_snapshot WHERE project_id=NEW.project_id AND revision_id=NEW.revision_id AND record_id=NEW.to_record_id AND kind='scope'))
BEGIN SELECT RAISE(ABORT,'scope parent links require scope records'); END;
CREATE TRIGGER scope_link_cycle BEFORE INSERT ON record_link
WHEN NEW.link_kind='scope_parent' AND EXISTS (
    WITH RECURSIVE ancestors(id) AS (
        SELECT NEW.to_record_id
        UNION
        SELECT l.to_record_id FROM ancestors a JOIN record_link l
          ON l.project_id=NEW.project_id AND l.revision_id=NEW.revision_id
          AND l.from_record_id=a.id AND l.link_kind='scope_parent'
    ) SELECT 1 FROM ancestors WHERE id=NEW.from_record_id)
BEGIN SELECT RAISE(ABORT,'scope inheritance cycle'); END;

CREATE TRIGGER view_valid_revision BEFORE INSERT ON narrative_view
WHEN NEW.sealed<>0 OR NOT EXISTS (SELECT 1 FROM revision WHERE project_id=NEW.project_id AND revision_id=NEW.revision_id AND sealed=1)
BEGIN SELECT RAISE(ABORT,'view requires sealed revision and starts open'); END;
CREATE TRIGGER view_seal_only BEFORE UPDATE ON narrative_view
WHEN NOT (OLD.sealed=0 AND NEW.sealed=1 AND NEW.project_id=OLD.project_id AND NEW.view_id=OLD.view_id
    AND NEW.revision_id=OLD.revision_id AND NEW.audience=OLD.audience AND NEW.policy_json=OLD.policy_json AND NEW.artifact_json=OLD.artifact_json)
BEGIN SELECT RAISE(ABORT,'view immutable except seal'); END;
CREATE TRIGGER view_claim_mode BEFORE INSERT ON view_item
WHEN EXISTS (SELECT 1 FROM record_snapshot WHERE project_id=NEW.project_id AND revision_id=NEW.revision_id
    AND record_id=NEW.record_id AND kind='claim' AND NEW.presentation_mode='fact')
    OR (NEW.presentation_mode='attributed_claim' AND NOT EXISTS (SELECT 1 FROM record_snapshot
        WHERE project_id=NEW.project_id AND revision_id=NEW.revision_id AND record_id=NEW.record_id AND kind='claim'))
BEGIN SELECT RAISE(ABORT,'a claim is not an objective fact'); END;

-- A type definition explicitly declares the record kind it describes.
CREATE TRIGGER record_type_kind BEFORE INSERT ON record_snapshot
WHEN NEW.definition_kind='type' AND NOT EXISTS (
    SELECT 1 FROM definition WHERE release_id=NEW.release_id AND definition_id=NEW.definition_id
        AND kind='type' AND json_extract(body_json,'$.record_kind')=NEW.kind)
BEGIN SELECT RAISE(ABORT,'type definition does not match record kind'); END;
CREATE TRIGGER revision_claim_attribution BEFORE UPDATE OF sealed ON revision
WHEN NEW.sealed=1 AND EXISTS (
    SELECT 1 FROM record_snapshot c WHERE c.project_id=NEW.project_id AND c.revision_id=NEW.revision_id
      AND c.kind='claim'
      AND NOT COALESCE(json_type(c.body_json,'$.attribution')='text'
           AND length(trim(json_extract(c.body_json,'$.attribution')))>0,0)
      AND NOT EXISTS (SELECT 1 FROM record_link l WHERE l.project_id=c.project_id AND l.revision_id=c.revision_id
             AND l.from_record_id=c.record_id AND l.link_kind='claimant'))
BEGIN SELECT RAISE(ABORT,'claim requires attribution'); END;

-- Query convenience views; callers MUST bind project/revision and apply disclosure.
CREATE VIEW accepted_assertion AS SELECT s.* FROM record_snapshot s JOIN revision r
    ON r.project_id=s.project_id AND r.revision_id=s.revision_id WHERE r.sealed=1 AND s.kind='assertion';
CREATE VIEW accepted_claim AS SELECT s.* FROM record_snapshot s JOIN revision r
    ON r.project_id=s.project_id AND r.revision_id=s.revision_id WHERE r.sealed=1 AND s.kind='claim';
CREATE VIEW accepted_branch_head AS SELECT b.project_id,b.branch_id,b.head_revision_id,r.release_id
    FROM branch b JOIN revision r ON r.project_id=b.project_id AND r.revision_id=b.head_revision_id WHERE r.sealed=1;

-- Append-only table guards. Drafts are rebuilt in transactions, not mutated.
CREATE TRIGGER evidence_node_no_update BEFORE UPDATE ON evidence_node
BEGIN SELECT RAISE(ABORT,'evidence_node is append-only'); END;
CREATE TRIGGER evidence_edge_no_update BEFORE UPDATE ON evidence_edge
BEGIN SELECT RAISE(ABORT,'evidence_edge is append-only'); END;
CREATE TRIGGER definition_no_update BEFORE UPDATE ON definition
BEGIN SELECT RAISE(ABORT,'definition is append-only'); END;
CREATE TRIGGER predicate_role_no_update BEFORE UPDATE ON predicate_role
BEGIN SELECT RAISE(ABORT,'predicate_role is append-only'); END;
CREATE TRIGGER definition_evidence_no_update BEFORE UPDATE ON definition_evidence
BEGIN SELECT RAISE(ABORT,'definition_evidence is append-only'); END;
CREATE TRIGGER project_no_update BEFORE UPDATE ON project
BEGIN SELECT RAISE(ABORT,'project is append-only'); END;
CREATE TRIGGER proposal_no_update BEFORE UPDATE ON proposal
BEGIN SELECT RAISE(ABORT,'proposal is append-only'); END;
CREATE TRIGGER record_identity_no_update BEFORE UPDATE ON record_identity
BEGIN SELECT RAISE(ABORT,'record_identity is append-only'); END;
CREATE TRIGGER record_snapshot_no_update BEFORE UPDATE ON record_snapshot
BEGIN SELECT RAISE(ABORT,'record_snapshot is append-only'); END;
CREATE TRIGGER fact_role_no_update BEFORE UPDATE ON fact_role
BEGIN SELECT RAISE(ABORT,'fact_role is append-only'); END;
CREATE TRIGGER record_link_no_update BEFORE UPDATE ON record_link
BEGIN SELECT RAISE(ABORT,'record_link is append-only'); END;
CREATE TRIGGER view_item_no_update BEFORE UPDATE ON view_item
BEGIN SELECT RAISE(ABORT,'view_item is append-only'); END;
CREATE TRIGGER evidence_node_no_delete BEFORE DELETE ON evidence_node
BEGIN SELECT RAISE(ABORT,'evidence_node is append-only'); END;
CREATE TRIGGER evidence_edge_no_delete BEFORE DELETE ON evidence_edge
BEGIN SELECT RAISE(ABORT,'evidence_edge is append-only'); END;
CREATE TRIGGER catalog_release_no_delete BEFORE DELETE ON catalog_release
BEGIN SELECT RAISE(ABORT,'catalog_release is append-only'); END;
CREATE TRIGGER definition_no_delete BEFORE DELETE ON definition
BEGIN SELECT RAISE(ABORT,'definition is append-only'); END;
CREATE TRIGGER predicate_role_no_delete BEFORE DELETE ON predicate_role
BEGIN SELECT RAISE(ABORT,'predicate_role is append-only'); END;
CREATE TRIGGER definition_evidence_no_delete BEFORE DELETE ON definition_evidence
BEGIN SELECT RAISE(ABORT,'definition_evidence is append-only'); END;
CREATE TRIGGER project_no_delete BEFORE DELETE ON project
BEGIN SELECT RAISE(ABORT,'project is append-only'); END;
CREATE TRIGGER branch_no_delete BEFORE DELETE ON branch
BEGIN SELECT RAISE(ABORT,'branch is append-only'); END;
CREATE TRIGGER proposal_no_delete BEFORE DELETE ON proposal
BEGIN SELECT RAISE(ABORT,'proposal is append-only'); END;
CREATE TRIGGER revision_no_delete BEFORE DELETE ON revision
BEGIN SELECT RAISE(ABORT,'revision is append-only'); END;
CREATE TRIGGER record_identity_no_delete BEFORE DELETE ON record_identity
BEGIN SELECT RAISE(ABORT,'record_identity is append-only'); END;
CREATE TRIGGER record_snapshot_no_delete BEFORE DELETE ON record_snapshot
BEGIN SELECT RAISE(ABORT,'record_snapshot is append-only'); END;
CREATE TRIGGER fact_role_no_delete BEFORE DELETE ON fact_role
BEGIN SELECT RAISE(ABORT,'fact_role is append-only'); END;
CREATE TRIGGER record_link_no_delete BEFORE DELETE ON record_link
BEGIN SELECT RAISE(ABORT,'record_link is append-only'); END;
CREATE TRIGGER narrative_view_no_delete BEFORE DELETE ON narrative_view
BEGIN SELECT RAISE(ABORT,'narrative_view is append-only'); END;
CREATE TRIGGER view_item_no_delete BEFORE DELETE ON view_item
BEGIN SELECT RAISE(ABORT,'view_item is append-only'); END;
CREATE TRIGGER definition_open_release BEFORE INSERT ON definition
WHEN NOT EXISTS (SELECT 1 FROM catalog_release WHERE release_id=NEW.release_id AND sealed=0)
BEGIN SELECT RAISE(ABORT,'catalog already sealed'); END;
CREATE TRIGGER predicate_role_open_release BEFORE INSERT ON predicate_role
WHEN NOT EXISTS (SELECT 1 FROM catalog_release WHERE release_id=NEW.release_id AND sealed=0)
BEGIN SELECT RAISE(ABORT,'catalog already sealed'); END;
CREATE TRIGGER definition_evidence_open_release BEFORE INSERT ON definition_evidence
WHEN NOT EXISTS (SELECT 1 FROM catalog_release WHERE release_id=NEW.release_id AND sealed=0)
BEGIN SELECT RAISE(ABORT,'catalog already sealed'); END;
CREATE TRIGGER record_snapshot_open_revision BEFORE INSERT ON record_snapshot
WHEN NOT EXISTS (SELECT 1 FROM revision WHERE project_id=NEW.project_id AND revision_id=NEW.revision_id AND sealed=0)
BEGIN SELECT RAISE(ABORT,'revision already sealed'); END;
CREATE TRIGGER fact_role_open_revision BEFORE INSERT ON fact_role
WHEN NOT EXISTS (SELECT 1 FROM revision WHERE project_id=NEW.project_id AND revision_id=NEW.revision_id AND sealed=0)
BEGIN SELECT RAISE(ABORT,'revision already sealed'); END;
CREATE TRIGGER record_link_open_revision BEFORE INSERT ON record_link
WHEN NOT EXISTS (SELECT 1 FROM revision WHERE project_id=NEW.project_id AND revision_id=NEW.revision_id AND sealed=0)
BEGIN SELECT RAISE(ABORT,'revision already sealed'); END;
CREATE TRIGGER view_item_open_view BEFORE INSERT ON view_item
WHEN NOT EXISTS (SELECT 1 FROM narrative_view WHERE project_id=NEW.project_id AND view_id=NEW.view_id AND sealed=0)
BEGIN SELECT RAISE(ABORT,'view already sealed'); END;
PRAGMA user_version = 1;
COMMIT;
