"""Trusted manual snapshot store. The host supplies the approval policy."""
import json
import sqlite3
from contextlib import contextmanager, nullcontext
from pathlib import Path
from uuid import uuid4

def resource(folder):
    root = Path(__file__).parent
    if root.is_file():
        from zipfile import Path as ZipPath
        return ZipPath(root) / folder
    return root / folder


SCHEMA = resource("schema")
RELEASE = "starter.v1"
FORMAT = "fantasy.snapshot.v1"
FIELDS = {
    "record_snapshot": "record_id kind definition_id definition_kind label polarity scope_id time_domain_id temporal_kind start_tick end_tick body_json provenance_json".split(),
    "fact_role": "fact_id predicate_id role_key ordinal target_record_id scalar_json".split(),
    "record_link": "from_record_id link_kind to_record_id".split(),
}


def encode(value):
    return json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":"))


def identifier(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("expected nonempty identifier")
    return value


class Repository:
    def __init__(self, path, approve):
        self.approve = approve
        self._db = db = sqlite3.connect(path, isolation_level=None)
        try:
            for setting in ("foreign_keys", "recursive_triggers"):
                db.execute(f"PRAGMA {setting}=ON")
                if db.execute(f"PRAGMA {setting}").fetchone() != (1,):
                    raise RuntimeError(setting)
            version = db.execute("PRAGMA user_version").fetchone()[0]
            if version == 0 and not db.execute("SELECT 1 FROM sqlite_schema").fetchone():
                self._install()
            elif version != 1:
                raise ValueError("unsupported database")
            if (db.execute("SELECT version,name FROM schema_migration").fetchall()
                    != [(1, "initial_graph_repository")] or
                    not db.execute("SELECT 1 FROM catalog_release WHERE release_id=? AND sealed=1",
                                   (RELEASE,)).fetchone()):
                raise ValueError("unsupported migration or catalog")
            from composer import PATTERNS
            installed = {key:json.loads(body) for key,body in db.execute(
                "SELECT definition_id,body_json FROM definition WHERE kind='pattern' AND release_id=?",
                (RELEASE,))}
            if installed != PATTERNS:
                raise ValueError("catalog patterns differ from the interpreter")
        except BaseException:
            db.close()
            raise

    def _install(self):
        # Both scripts have standalone transaction wrappers. Use one outer
        # transaction so a seed failure leaves a fresh database retryable.
        with self._write() as db:
            for name in ("001_initial.sql", "002_starter_catalog.sql"):
                script = (SCHEMA / name).read_text(encoding="utf8")
                _, begin, body = script.partition("BEGIN IMMEDIATE;")
                body, end, tail = body.rpartition("COMMIT;")
                if not begin or not end or tail.strip():
                    raise ValueError(f"unexpected transaction wrapper in {name}")
                statement = ""
                for line in body.splitlines(keepends=True):
                    statement += line
                    if sqlite3.complete_statement(statement):
                        db.execute(statement)
                        statement = ""
                if statement.strip():
                    raise ValueError(f"incomplete statement in {name}")

    def close(self):
        self._db.close()

    @contextmanager
    def _write(self):
        self._db.execute("BEGIN IMMEDIATE")
        try:
            yield self._db
            self._db.commit()
        except BaseException:
            self._db.rollback()
            raise

    def _authorize(self, command):
        ref = self.approve(encode(command))
        if not ref:
            raise PermissionError("approval required")
        return identifier(ref)

    def projects(self):
        return self._db.execute("SELECT project_id,label FROM project ORDER BY rowid DESC").fetchall()

    def trace(self, project, revision):
        row = self._db.execute("""SELECT trace_json FROM revision JOIN proposal
            USING(project_id,proposal_id) WHERE project_id=? AND revision_id=? AND sealed=1""",
            (project, revision)).fetchone()
        return json.loads(row[0]) if row else {}

    def head(self, project, branch="main"):
        row = self._db.execute("""SELECT head_revision_id FROM accepted_branch_head
            WHERE project_id=? AND branch_id=?""", (project, branch)).fetchone()
        if not row:
            raise KeyError((project, branch))
        return row[0]

    def fork(self, project, branch, revision):
        with self._write() as db:
            self.export(project, revision)
            self._authorize(dict(fork=identifier(branch), project=project, revision=revision))
            db.execute("INSERT INTO branch VALUES(?,?,?,?)", (project, branch, branch, revision))

    def export(self, project, revision):
        key = (identifier(project), identifier(revision))
        if not self._db.execute("""SELECT 1 FROM revision WHERE project_id=? AND revision_id=?
                AND sealed=1 AND release_id=?""", (*key, RELEASE)).fetchone():
            raise KeyError(key)
        result = dict(format=FORMAT, release=RELEASE, project=project, revision=revision)
        for table, fields in FIELDS.items():
            rows = self._db.execute(f"""SELECT {','.join(fields)} FROM {table}
                WHERE project_id=? AND revision_id=?""", key)
            result[table] = sorted((dict(zip(fields, row)) for row in rows), key=encode)
        return result

    def load(self, project, branch="main"):
        return self.export(project, self.head(project, branch))

    def create(self, project, label, operation):
        return self._commit(identifier(project), "main", identifier(operation),
                            dict(label=identifier(label)), None)

    def create_from_preview(self, label, operation, snapshot, trace):
        """Accept the initial draft and its empty root as a single transaction."""
        project = snapshot["project"]
        with self._write():
            root = self.create(project, label, "init")
            return self.edit(project, "main", operation, dict(snapshot, revision=root), trace=trace)

    def edit(self, project, branch, operation, snapshot, *, trace=None):
        """Import a complete replacement based on a pinned export."""
        data = json.loads(encode(snapshot))
        if (not isinstance(data, dict) or set(data) != set(FIELDS) | {"format","release","project","revision"}
                or data["format"] != FORMAT or data["project"] != project or data["release"] != RELEASE):
            raise ValueError("incompatible envelope")
        base = identifier(data["revision"])
        for table, fields in FIELDS.items():
            rows = data[table]
            if not isinstance(rows, list):
                raise ValueError(table)
            for row in rows:
                if not isinstance(row, dict) or set(row) != set(fields):
                    raise ValueError(table)
                for field, value in row.items():
                    if field in ("ordinal", "start_tick", "end_tick"):
                        if value is not None and type(value) is not int:
                            raise ValueError(field)
                    elif value is not None and not isinstance(value, str):
                        raise ValueError(field)
                    elif field.endswith("_id") and value is not None:
                        identifier(value)
            rows.sort(key=encode)
        return self._commit(identifier(project), identifier(branch), identifier(operation), data, base, trace)

    def _commit(self, project, branch, operation, data, base, trace=None):
        command = dict(project=project, branch=branch, operation=operation, data=data)
        if trace is not None:
            command["trace"] = json.loads(encode(trace))
        transaction = nullcontext(self._db) if self._db.in_transaction else self._write()
        with transaction as db:
            old = db.execute("""SELECT r.revision_id,r.parent_revision_id,p.request_json,w.label
                FROM revision r JOIN project w USING(project_id)
                LEFT JOIN proposal p USING(project_id,proposal_id)
                WHERE r.project_id=? AND r.operation_id=? AND r.sealed=1""",
                (project, operation)).fetchone()
            if old:
                if old[1] != base or (old[2] != encode(command) if base else old[3] != data["label"]):
                    raise ValueError("operation reused")
                return old[0]

            revision = uuid4().hex
            proposal = None
            if base:
                if self.head(project, branch) != base:
                    raise ValueError("stale base")
                before = self.export(project, base)
                effects = []
                for table in FIELDS:
                    a, b = (set(map(encode, doc[table])) for doc in (before, data))
                    for action, rows in (("remove", a-b), ("add", b-a)):
                        effects.extend([action, table, json.loads(row)] for row in sorted(rows))
                if not effects:
                    raise ValueError("no changes")
                proposal = uuid4().hex
                db.execute("INSERT INTO proposal VALUES(?,?,?,?,?,?,?,?,?,?)",
                           (project, proposal, branch, base, RELEASE, "ready", encode(command),
                            encode(effects), "[]", encode(command.get("trace", {"source":"manual"}))))
            else:
                db.execute("INSERT INTO project VALUES(?,?)", (project, data["label"]))
                db.execute("INSERT INTO branch VALUES(?,?,?,NULL)", (project, branch, "Main"))
            ref = self._authorize(command)
            db.execute("""INSERT INTO revision(project_id,revision_id,authored_on_branch,
                parent_revision_id,release_id,operation_id,proposal_id,authorization_ref)
                VALUES(?,?,?,?,?,?,?,?)""", (project, revision, branch, base, RELEASE, operation, proposal, ref))
            if base:
                self._insert(project, revision, data)
                if db.execute("PRAGMA foreign_key_check").fetchone():
                    raise sqlite3.IntegrityError("missing reference")
                from semantics import validate
                validate(data, before)
            db.execute("UPDATE revision SET sealed=1 WHERE project_id=? AND revision_id=?", (project, revision))
            if base and self.export(project, revision) != dict(data, revision=revision):
                raise ValueError("stored snapshot differs from approved edit")
            db.execute("UPDATE branch SET head_revision_id=? WHERE project_id=? AND branch_id=?",
                       (revision, project, branch))
            return revision

    def _insert(self, project, revision, data):
        for row in data["record_snapshot"]:
            self._db.execute("""INSERT INTO record_identity VALUES(?,?,?)
                ON CONFLICT(project_id,record_id) DO NOTHING""", (project, row["record_id"], row["kind"]))
        for table, fields in FIELDS.items():
            common = dict(project_id=project, revision_id=revision)
            if table != "record_link":
                common["release_id"] = RELEASE
            columns = [*common, *fields]
            sql = f"INSERT INTO {table} ({','.join(columns)}) VALUES ({','.join('?' for _ in columns)})"
            self._db.executemany(sql, ((*common.values(), *(row[k] for k in fields)) for row in data[table]))
