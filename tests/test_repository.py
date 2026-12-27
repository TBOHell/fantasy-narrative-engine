import sqlite3
import tempfile
import unittest
from pathlib import Path

from repository import Repository


def graph(doc):
    for key, kind, definition in [
        ("local", "scope", "type.scope"), ("outer", "scope", "type.scope"),
        ("ruin", "entity", "type.monument"), ("maker", "entity", "type.being"),
        ("origin", "assertion", "built_by"),
    ]:
        fact = kind == "assertion"
        doc["record_snapshot"].append(dict(
            record_id=key, kind=kind, definition_id=definition, label=key,
            definition_kind="predicate" if fact else "type",
            polarity="positive" if fact else None, scope_id=None if kind == "scope" else "local",
            time_domain_id=None, temporal_kind="unspecified", start_tick=None, end_tick=None,
            body_json="{}", provenance_json='{"origin":"manual"}'))
    for role, target in [("structure", "ruin"), ("builder", "maker")]:
        doc["fact_role"].append(dict(fact_id="origin", predicate_id="built_by", role_key=role,
                                     ordinal=0, target_record_id=target, scalar_json=None))
    doc["record_link"].append(dict(from_record_id="local", link_kind="scope_parent", to_record_id="outer"))
    return doc


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "world.db"
        self.repo = self.open_store()
        self.root = self.repo.create("p", "World", "init")
        self.doc = graph(self.repo.load("p"))

    def open_store(self):
        store = Repository(self.path, lambda command: "fixture")
        self.addCleanup(store.close)
        return store

    def save(self):
        return self.repo.edit("p", "main", "save", self.doc)

    def test_fork_and_reload(self):
        first = self.save()
        other = self.open_store()
        other.fork("p", "alt", first)
        doc = other.load("p", "alt")
        doc["record_snapshot"][0]["label"] = "Changed"
        other.edit("p", "alt", "rename", doc)
        self.assertEqual(self.repo.head("p"), first)
        self.assertNotEqual(self.repo.load("p")["record_snapshot"], doc["record_snapshot"])
        for table in ("fact_role", "record_link"):
            self.assertEqual(self.repo.load("p", "alt")[table], doc[table])
        self.assertEqual(self.repo.export("p", self.root)["record_snapshot"], [])

    def test_receipt_after_advance(self):
        first = self.save()
        edit = self.repo.load("p")
        edit["record_snapshot"][0]["label"] = "New"
        latest = self.repo.edit("p", "main", "next", edit)
        self.doc["record_snapshot"].reverse()
        self.assertEqual(self.save(), first)
        self.assertEqual(self.repo.create("p", "World", "init"), self.root)
        self.assertEqual(self.repo.head("p"), latest)
        self.doc["record_snapshot"][0]["label"] = "Other"
        with self.assertRaisesRegex(ValueError, "reused"):
            self.save()

    def test_stale_writer(self):
        other = self.open_store()
        self.save()
        with self.assertRaisesRegex(ValueError, "stale"):
            other.edit("p", "main", "concurrent", self.doc)

    def test_rollback(self):
        for row, field in [(self.doc["record_snapshot"][-1], "scope_id"),
                           (self.doc["fact_role"][0], "target_record_id"),
                           (self.doc["record_link"][0], "to_record_id")]:
            value = row[field]
            row[field] = "missing"
            with self.assertRaises(sqlite3.IntegrityError):
                self.save()
            row[field] = value
            self.assertEqual(self.repo.head("p"), self.root)
            for table in ("proposal", "record_identity"):
                self.assertEqual(self.repo._db.execute(f"SELECT count(*) FROM {table}").fetchone(), (0,))
        self.save()

    def test_denied(self):
        self.repo.approve = lambda command: None
        with self.assertRaises(PermissionError):
            self.save()
        self.assertEqual(self.repo.head("p"), self.root)

    def test_invalid_envelopes(self):
        for change in [dict(project="q"), dict(format="unknown"), dict(release="future"),
                       dict(extra=True), dict(record_snapshot=[{}])]:
            with self.assertRaises(ValueError):
                self.repo.edit("p", "main", "bad", dict(self.doc, **change))
        with self.assertRaisesRegex(ValueError, "no changes"):
            self.repo.edit("p", "main", "nothing", self.repo.load("p"))

    def test_unrelated_database(self):
        path = self.path.with_name("unrelated.db")
        db = sqlite3.connect(path)
        self.addCleanup(db.close)
        db.execute("CREATE TABLE unrelated(x)")
        with self.assertRaises(ValueError):
            Repository(path, None)
        self.assertEqual(db.execute("PRAGMA user_version").fetchone(), (0,))

    def test_failed_seed_can_retry(self):
        from unittest.mock import patch
        from repository import SCHEMA
        path = self.path.with_name("retry.db")
        (path.parent / "001_initial.sql").write_bytes((SCHEMA / "001_initial.sql").read_bytes())
        (path.parent / "002_starter_catalog.sql").write_text(
            "BEGIN IMMEDIATE;\nINSERT INTO missing VALUES(1);\nCOMMIT;")
        with patch("repository.SCHEMA", path.parent), self.assertRaises(sqlite3.OperationalError):
            Repository(path, None)
        store = Repository(path, lambda command: "fixture")
        self.addCleanup(store.close)
        self.assertEqual(store.create("p", "World", "init"), store.head("p"))
