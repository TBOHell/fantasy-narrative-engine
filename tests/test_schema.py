"""Schema/contract tests, using tiny hand-authored fixtures, not world simulations."""
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RELEASE = "starter.v1"

def connect(path=":memory:"):
    c = sqlite3.connect(path, isolation_level=None)
    c.execute("PRAGMA foreign_keys=ON")
    c.execute("PRAGMA recursive_triggers=ON")
    return c

def install(c):
    for file in ("001_initial.sql", "002_starter_catalog.sql"):
        c.executescript((ROOT/"schema"/file).read_text())

def record(c, rev, id, kind, definition, *, project="p", scope=None, polarity=None, body=None, label=None):
    c.execute("INSERT OR IGNORE INTO record_identity VALUES(?,?,?)",(project,id,kind))
    c.execute("""INSERT INTO record_snapshot(project_id,revision_id,record_id,kind,release_id,
        definition_id,definition_kind,label,polarity,scope_id,body_json,provenance_json)
        VALUES(?,?,?,?,?,?,?,?,?,?,?,?)""",
        (project,rev,id,kind,RELEASE,definition,"predicate" if kind in ("assertion","claim") else "type",
         label or id,polarity,scope,json.dumps(body or {}),'{"origin":"manual_fixture"}'))

def bind(c, rev, fact, predicate, key, *, target=None, value=None, ordinal=0, project="p"):
    c.execute("""INSERT INTO fact_role VALUES(?,?,?,?,?,?,?,?,?)""",
        (project,rev,fact,RELEASE,predicate,key,ordinal,target,json.dumps(value) if value is not None else None))

def link(c, rev, source, kind, target):
    c.execute("INSERT INTO record_link VALUES(?,?,?,?,?)",("p",rev,source,kind,target))

def start(c, rev, *, branch="main", parent=None, proposal=None, operation=None, project="p", release=RELEASE):
    c.execute("""INSERT INTO revision(project_id,revision_id,authored_on_branch,parent_revision_id,release_id,
        operation_id,proposal_id,authorization_ref) VALUES(?,?,?,?,?,?,?,?)""",
        (project,rev,branch,parent,release,operation or rev,proposal,"test-authorized"))

def proposal(c, id, base="r0", branch="main", outcome="ready", project="p"):
    c.execute("INSERT INTO proposal VALUES(?,?,?,?,?,?,?,?,?,?)",
        (project,id,branch,base,RELEASE,outcome,"{}","[]","[]","{}"))

def seal(c, rev, branch="main", project="p"):
    c.execute("UPDATE revision SET sealed=1 WHERE project_id=? AND revision_id=?",(project,rev))
    c.execute("UPDATE branch SET head_revision_id=? WHERE project_id=? AND branch_id=?",(rev,project,branch))

def root(c, project="p"):
    c.execute("INSERT INTO project VALUES(?,?)",(project,"Fixture world"))
    c.execute("INSERT INTO branch VALUES(?,?,?,NULL)",(project,"main","Main"))
    start(c,"r0",project=project)
    record(c,"r0","world","world","type.world",project=project)
    record(c,"r0","scope","scope","type.scope",project=project)
    record(c,"r0","realm","realm","type.realm",project=project,scope="scope")
    record(c,"r0","ruin","entity","type.monument",project=project,scope="scope")
    record(c,"r0","candidate","entity","type.concept",project=project,scope="scope",body={"referent_status":"claimed"})
    record(c,"r0","builder","entity","type.being",project=project,scope="scope")
    seal(c,"r0",project=project)

def copy_snapshot(c, source, dest):
    # Example reference implementation for fixture snapshots only.
    c.execute("""INSERT INTO record_snapshot(project_id,revision_id,record_id,kind,release_id,definition_id,definition_kind,
        label,polarity,scope_id,time_domain_id,temporal_kind,start_tick,end_tick,body_json,provenance_json)
        SELECT project_id,?,record_id,kind,release_id,definition_id,definition_kind,label,polarity,scope_id,
        time_domain_id,temporal_kind,start_tick,end_tick,body_json,provenance_json
        FROM record_snapshot WHERE project_id='p' AND revision_id=?""",(dest,source))
    c.execute("""INSERT INTO fact_role SELECT project_id,?,fact_id,release_id,predicate_id,role_key,ordinal,target_record_id,scalar_json
        FROM fact_role WHERE project_id='p' AND revision_id=?""",(dest,source))
    c.execute("""INSERT INTO record_link SELECT project_id,?,from_record_id,link_kind,to_record_id
        FROM record_link WHERE project_id='p' AND revision_id=?""",(dest,source))

class SchemaTests(unittest.TestCase):
    def setUp(self):
        self.c=connect()
        install(self.c)
        self.c.execute("BEGIN")
        root(self.c)
        self.c.execute("COMMIT")
    def tearDown(self):
        self.c.close()
    def draft(self, rev="r1", base="r0", branch="main", prop="p1"):
        self.c.execute("BEGIN")
        proposal(self.c,prop,base,branch)
        start(self.c,rev,parent=base,branch=branch,proposal=prop)
        copy_snapshot(self.c,base,rev)
    def head(self, branch="main"):
        return self.c.execute("SELECT head_revision_id FROM accepted_branch_head WHERE project_id='p' AND branch_id=?",(branch,)).fetchone()[0]
    def fact(self, rev="r1", kind="assertion", id="fact", body=None):
        record(self.c,rev,id,kind,"built_by",scope="scope",polarity="positive",body=body)
        bind(self.c,rev,id,"built_by","structure",target="ruin")
        bind(self.c,rev,id,"built_by","builder",target="candidate" if kind=="claim" else "builder")
    def test_schema_integrity(self):
        self.assertEqual(self.c.execute("PRAGMA integrity_check").fetchone(),("ok",))
        self.assertEqual(self.c.execute("PRAGMA foreign_key_check").fetchall(),[])
        self.assertEqual(self.c.execute("PRAGMA user_version").fetchone(),(1,))
        self.assertEqual(self.c.execute("PRAGMA foreign_keys").fetchone(),(1,))
    def test_catalog_release_frozen(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("UPDATE definition SET body_json='{}' WHERE release_id=?",(RELEASE,))
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("INSERT INTO definition VALUES(?,?,?,?,?)",(RELEASE,"new",1,"type",'{}'))
    def test_new_release_does_not_reinterpret_old_revision(self):
        self.c.execute("INSERT INTO catalog_release VALUES('starter.v2','Future',0)")
        self.c.execute("INSERT INTO definition VALUES('starter.v2','type.realm',2,'type','{\"record_kind\":\"realm\"}')")
        self.c.execute("UPDATE catalog_release SET sealed=1 WHERE release_id='starter.v2'")
        self.assertEqual(self.c.execute("SELECT release_id FROM record_snapshot WHERE record_id='realm'").fetchone(),(RELEASE,))
    def test_snapshot_read_only(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("UPDATE record_snapshot SET label='Changed' WHERE record_id='ruin'")
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("DELETE FROM record_snapshot WHERE record_id='ruin'")
        with self.assertRaises(sqlite3.IntegrityError):
            record(self.c,"r0","new","entity","type.being",scope="scope")
    def test_replace_cannot_overwrite_sealed_snapshot(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("INSERT OR REPLACE INTO project VALUES('p','Other')")
    def test_sealed_revision_cannot_reopen(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("UPDATE revision SET sealed=0 WHERE revision_id='r0'")
    def test_proposal_is_not_canon(self):
        proposal(self.c,"pending")
        self.assertEqual(self.head(),"r0")
        self.assertEqual(self.c.execute("SELECT count(*) FROM revision").fetchone(),(1,))
    def test_claim_is_not_assertion(self):
        self.draft()
        self.fact(kind="claim",body={"attribution":"A local chronicler"})
        seal(self.c,"r1")
        self.c.execute("COMMIT")
        self.assertEqual(self.c.execute("SELECT count(*) FROM accepted_claim WHERE revision_id='r1'").fetchone(),(1,))
        self.assertEqual(self.c.execute("SELECT count(*) FROM accepted_assertion WHERE revision_id='r1'").fetchone(),(0,))
    def test_claim_requires_attribution(self):
        self.draft(); self.fact(kind="claim")
        with self.assertRaisesRegex(sqlite3.IntegrityError,"attribution"):
            seal(self.c,"r1")
        self.c.execute("ROLLBACK")
    def test_required_role_missing(self):
        self.draft()
        record(self.c,"r1","fact","assertion","built_by",scope="scope",polarity="positive")
        bind(self.c,"r1","fact","built_by","structure",target="ruin")
        with self.assertRaisesRegex(sqlite3.IntegrityError,"cardinality"):
            seal(self.c,"r1")
        self.c.execute("ROLLBACK")
        self.assertEqual(self.head(),"r0")
    def test_extra_role_binding_rejected_at_seal(self):
        self.draft(); self.fact()
        bind(self.c,"r1","fact","built_by","builder",target="realm",ordinal=1)
        with self.assertRaisesRegex(sqlite3.IntegrityError,"cardinality"):
            seal(self.c,"r1")
        self.c.execute("ROLLBACK")
    def test_record_role_cannot_receive_scalar(self):
        self.draft()
        record(self.c,"r1","fact","assertion","built_by",scope="scope",polarity="positive")
        with self.assertRaisesRegex(sqlite3.IntegrityError,"role binding"):
            bind(self.c,"r1","fact","built_by","structure",value="ruin")
        self.c.execute("ROLLBACK")
    def test_role_kind_filter(self):
        self.draft()
        record(self.c,"r1","fact","assertion","topology",scope="scope",polarity="positive")
        with self.assertRaisesRegex(sqlite3.IntegrityError,"role binding"):
            bind(self.c,"r1","fact","topology","realm",target="ruin")
        self.c.execute("ROLLBACK")
    def test_distinct_kind_for_stable_id(self):
        self.draft()
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("INSERT INTO record_identity VALUES('p','ruin','realm')")
        self.c.execute("ROLLBACK")
    def test_type_definition_kind_checked(self):
        self.draft()
        with self.assertRaisesRegex(sqlite3.IntegrityError,"type definition"):
            record(self.c,"r1","bad","entity","type.realm")
        self.c.execute("ROLLBACK")
    def test_invalid_temporal_range(self):
        self.draft()
        record(self.c,"r1","clock","time_domain","type.time_domain",body={"kind":"linear"})
        self.c.execute("INSERT INTO record_identity VALUES('p','event','event')")
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("""INSERT INTO record_snapshot(project_id,revision_id,record_id,kind,release_id,definition_id,definition_kind,
                time_domain_id,temporal_kind,start_tick,end_tick,provenance_json)
                VALUES('p','r1','event','event',?,'type.event','type','clock','interval',7,5,'{}')""",(RELEASE,))
        self.c.execute("ROLLBACK")
    def test_missing_scope_fails_transaction(self):
        self.draft()
        record(self.c,"r1","orphan","entity","type.being",scope="missing")
        seal(self.c,"r1")
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("COMMIT")
        self.c.execute("ROLLBACK")
        self.assertEqual(self.head(),"r0")
    def test_scope_cycles_rejected(self):
        self.draft()
        record(self.c,"r1","local","scope","type.scope")
        link(self.c,"r1","local","scope_parent","scope")
        with self.assertRaisesRegex(sqlite3.IntegrityError,"cycle"):
            link(self.c,"r1","scope","scope_parent","local")
        self.c.execute("ROLLBACK")
    def test_scope_ancestry_explicit(self):
        self.draft()
        record(self.c,"r1","local","scope","type.scope")
        record(self.c,"r1","other","scope","type.scope")
        link(self.c,"r1","local","scope_parent","scope")
        ids=self.c.execute("""WITH RECURSIVE a(id) AS (VALUES('local') UNION
            SELECT l.to_record_id FROM a JOIN record_link l ON l.from_record_id=a.id
            AND l.project_id='p' AND l.revision_id='r1' AND l.link_kind='scope_parent')
            SELECT id FROM a ORDER BY id""").fetchall()
        self.assertEqual(ids,[("local",),("scope",)])
        self.c.execute("ROLLBACK")
    def test_branch_isolation_and_history(self):
        self.c.execute("INSERT INTO branch VALUES('p','alt','Alternative','r0')")
        self.draft(branch="alt")
        self.fact()
        seal(self.c,"r1","alt"); self.c.execute("COMMIT")
        self.assertEqual(self.head("main"),"r0")
        self.assertEqual(self.head("alt"),"r1")
        self.assertEqual(self.c.execute("SELECT count(*) FROM accepted_assertion WHERE revision_id='r0'").fetchone(),(0,))
        self.assertEqual(self.c.execute("SELECT count(*) FROM accepted_assertion WHERE revision_id='r1'").fetchone(),(1,))
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("UPDATE branch SET head_revision_id='r1' WHERE branch_id='main'")
    def test_stale_proposal_cannot_commit(self):
        proposal(self.c,"stale")
        self.draft(); seal(self.c,"r1"); self.c.execute("COMMIT")
        with self.assertRaisesRegex(sqlite3.IntegrityError,"stale"):
            start(self.c,"r2",parent="r0",proposal="stale")
    def test_failed_proposal_cannot_commit(self):
        proposal(self.c,"blocked",outcome="conflict")
        with self.assertRaisesRegex(sqlite3.IntegrityError,"invalid"):
            start(self.c,"r1",parent="r0",proposal="blocked")
    def test_operation_reuse_rejected_and_receipt_queryable(self):
        self.draft(); seal(self.c,"r1"); self.c.execute("COMMIT")
        proposal(self.c,"p2",base="r1")
        with self.assertRaises(sqlite3.IntegrityError):
            start(self.c,"r2",parent="r1",proposal="p2",operation="r1")
        self.assertEqual(self.c.execute("SELECT revision_id FROM revision WHERE project_id='p' AND operation_id='r1' AND sealed=1").fetchone(),("r1",))
    def test_query_examples_nary_roles_and_claim_separation(self):
        self.draft()
        self.fact(id="objective")
        self.fact(id="belief",kind="claim",body={"attribution":"Chronicler"})
        record(self.c,"r1","route","assertion","route",scope="scope",polarity="positive")
        bind(self.c,"r1","route","route","origin",target="ruin")
        bind(self.c,"r1","route","route","destination",target="realm")
        bind(self.c,"r1","route","route","condition",value="when the stair opens")
        seal(self.c,"r1"); self.c.execute("COMMIT")
        statements=[]; buf=""
        for line in (ROOT/"schema"/"query_examples.sql").read_text().splitlines(True):
            buf+=line
            if sqlite3.complete_statement(buf):
                statements.append(buf); buf=""
        params={"project_id":"p","branch_id":"main","revision_id":"r1",
                "record_id":"ruin","scope_id":"scope","max_scopes_plus_one":5,"operation_id":"r1"}
        results=[self.c.execute(sql,params).fetchall() for sql in statements]
        self.assertEqual(results[0],[("r1",RELEASE)])
        self.assertEqual({row[0] for row in results[1]},{"objective","route"})
        self.assertEqual(sum(row[0]=="route" for row in results[1]),3)
        self.assertEqual({row[0] for row in results[2]},{"belief"})
        self.assertEqual(results[3],[("scope",)])
        self.assertEqual(results[4][0][0],"r1")
    def test_cross_project_head_rejected(self):
        self.c.execute("BEGIN")
        root(self.c,"q")
        proposal(self.c,"qonly",project="q")
        start(self.c,"qonly",parent="r0",proposal="qonly",project="q")
        seal(self.c,"qonly",project="q")
        self.c.execute("COMMIT")
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("INSERT INTO branch VALUES('p','bad','Bad','qonly')")
        self.assertEqual(self.c.execute("SELECT count(*) FROM record_snapshot WHERE project_id='q' AND record_id='ruin'").fetchone(),(1,))
    def test_cross_project_role_target_rejected(self):
        self.c.execute("BEGIN"); root(self.c,"q")
        record_id="only_q"
        # Build a new revision in q with unique ID; p cannot reference it by ID alone.
        proposal(self.c,"qq",project="q")
        start(self.c,"r1",parent="r0",proposal="qq",project="q")
        record(self.c,"r1",record_id,"entity","type.being",project="q")
        seal(self.c,"r1",project="q"); self.c.execute("COMMIT")
        self.draft()
        record(self.c,"r1","fact","assertion","built_by",scope="scope",polarity="positive")
        with self.assertRaisesRegex(sqlite3.IntegrityError,"role binding"):
            bind(self.c,"r1","fact","built_by","builder",target=record_id)
        self.c.execute("ROLLBACK")
    def test_view_not_canon_and_claim_mode(self):
        self.draft(); self.fact(kind="claim",body={"attribution":"Witness"})
        seal(self.c,"r1"); self.c.execute("COMMIT")
        self.c.execute("BEGIN")
        self.c.execute("INSERT INTO narrative_view(project_id,view_id,revision_id,audience,policy_json,artifact_json) VALUES('p','v','r1','reader','{}','{}')")
        with self.assertRaisesRegex(sqlite3.IntegrityError,"claim"):
            self.c.execute("INSERT INTO view_item VALUES('p','v','r1',0,'fact','fact')")
        self.c.execute("INSERT INTO view_item VALUES('p','v','r1',0,'fact','attributed_claim')")
        self.c.execute("UPDATE narrative_view SET sealed=1 WHERE view_id='v'")
        self.c.execute("COMMIT")
        self.assertEqual(self.head(),"r1")
        self.assertEqual(self.c.execute("SELECT count(*) FROM accepted_assertion WHERE revision_id='r1'").fetchone(),(0,))
        with self.assertRaises(sqlite3.IntegrityError):
            self.c.execute("INSERT INTO view_item VALUES('p','v','r1',1,'ruin','reference')")
    def test_reopen_and_rollback(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"world.sqlite"
            c=connect(path); install(c)
            c.execute("BEGIN"); root(c); c.execute("COMMIT")
            c.execute("BEGIN"); proposal(c,"p1"); start(c,"r1",parent="r0",proposal="p1")
            c.close() # uncommitted transaction rolls back
            c=connect(path)
            self.assertEqual(c.execute("SELECT head_revision_id FROM accepted_branch_head").fetchone(),("r0",))
            self.assertEqual(c.execute("SELECT count(*) FROM revision").fetchone(),(1,))
            self.assertEqual(c.execute("PRAGMA foreign_key_check").fetchall(),[])
            c.close()

class CatalogTests(unittest.TestCase):
    def test_contract_references_and_limits(self):
        data=json.loads((ROOT/"catalog"/"starter_catalog.json").read_text())
        self.assertEqual(len(data["patterns"]),13)
        families=set()
        ids=set()
        for p in data["patterns"]:
            self.assertNotIn(p["id"],ids); ids.add(p["id"]); families.add(p["family"])
            names={r["name"]:r for r in p["roles"]}
            self.assertEqual(len(names),len(p["roles"]))
            for role in names.values():
                if "type" in role:
                    self.assertIn(role["type"].removeprefix("type."),data["types"])
            self.assertEqual(p["limits"]["max_effects"],len(p["effects"]))
            count=0
            created=set()
            def references(v):
                if isinstance(v,str) and v.startswith("$"):
                    self.assertIn(v[1:],names)
                    self.assertTrue(names[v[1:]]["source"]!="new" or v[1:] in created)
                elif isinstance(v,list):
                    for value in v: references(value)
                elif isinstance(v,dict):
                    for value in v.values(): references(value)
            for e in p["effects"]:
                references(e)
                if e["op"]=="add_record":
                    count+=1
                    self.assertEqual(names[e["role"]]["source"],"new")
                    self.assertEqual(names[e["role"]]["type"],e["type"])
                    self.assertNotIn(e["role"],created); created.add(e["role"])
                elif e["op"] in ("add_assertion","add_claim"):
                    count+=1
                    specs={spec["key"]:spec for spec in data["predicates"][e["predicate"]]}
                    self.assertLessEqual(set(e["bindings"]),set(specs))
                    self.assertLessEqual({key for key,spec in specs.items() if spec["min"]>0},set(e["bindings"]))
                    for key,value in e["bindings"].items():
                        if specs[key]["mode"]=="record":
                            self.assertTrue(value.startswith("$"))
                            self.assertNotEqual(names[value[1:]]["source"],"author_value")
                        elif value.startswith("$"):
                            self.assertEqual(names[value[1:]]["source"],"author_value")
                    if e["op"]=="add_claim": self.assertIn("attribution",e)
                else:
                    self.assertIn(e["op"],("add_link","select_view","hold"))
            self.assertEqual(count,p["limits"]["max_new_records"])
        self.assertEqual(families,{"topology","subsistence","culture","magic_technology","divinity","history","narrative","control"})
    def test_seed_matches_catalog(self):
        c=connect(); install(c)
        data=json.loads((ROOT/"catalog"/"starter_catalog.json").read_text())
        rows={key:json.loads(body) for key,body in c.execute("SELECT definition_id,body_json FROM definition WHERE kind='pattern'")}
        self.assertEqual(rows,{p["id"]:p for p in data["patterns"]})
        types={key:json.loads(body)["record_kind"] for key,body in c.execute("SELECT definition_id,body_json FROM definition WHERE kind='type'")}
        self.assertEqual(types,{"type."+key:kind for key,kind in data["types"].items()})
        for key,roles in data["predicates"].items():
            actual=c.execute("SELECT role_key,value_mode,target_kind,min_count,max_count FROM predicate_role WHERE predicate_id=? ORDER BY role_key",(key,)).fetchall()
            expected=sorted((r["key"],r["mode"],r["target_kind"],r["min"],r["max"]) for r in roles)
            self.assertEqual(actual,expected)
        self.assertEqual(c.execute("SELECT sealed FROM catalog_release").fetchone(),(1,)); c.close()

if __name__=="__main__":
    unittest.main()
