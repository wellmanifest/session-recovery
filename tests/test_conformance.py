#!/usr/bin/env python3
"""
Tests for wellmanifest/session-recovery conformance tool.
"""

import json
import sqlite3
import subprocess
import tempfile
from pathlib import Path
import unittest

CONFORMANCE = Path(__file__).resolve().parent.parent / "standard" / "conformance.py"


class TestSessionRecovery(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp_dir.name)

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_healthy_sqlite_check(self):
        db_path = self.root / "healthy.db"
        conn = sqlite3.connect(str(db_path))
        conn.execute("CREATE TABLE steps (idx INTEGER PRIMARY KEY, content TEXT);")
        conn.execute("INSERT INTO steps VALUES (1, 'Hello'), (2, 'World');")
        conn.commit()
        conn.close()

        res = subprocess.run([str(CONFORMANCE), "check", str(db_path)], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0)
        data = json.loads(res.stdout)
        self.assertEqual(data["status"], "HEALTHY")
        self.assertEqual(data["stepCount"], 2)

    def test_corrupted_sqlite_salvage(self):
        db_path = self.root / "broken.db"
        conn = sqlite3.connect(str(db_path))
        conn.execute("CREATE TABLE steps (idx INTEGER PRIMARY KEY, content TEXT);")
        conn.execute("INSERT INTO steps VALUES (1, 'Step 1'), (2, 'Step 2');")
        conn.commit()
        conn.close()

        out_path = self.root / "recovered.db"
        receipt_path = self.root / "receipt.json"

        res = subprocess.run([
            str(CONFORMANCE), "salvage", str(db_path),
            "--out", str(out_path),
            "--receipt", str(receipt_path)
        ], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0)

        with open(receipt_path) as f:
            receipt = json.load(f)

        self.assertEqual(receipt["status"], "COMPLETED")
        self.assertEqual(receipt["salvagedStepCount"], 2)
        self.assertTrue(out_path.exists())

    def test_rehydrate_envelope(self):
        ticket_dir = self.root / "project" / "ticket-001"
        ticket_dir.mkdir(parents=True)
        (ticket_dir / "intent.json").write_text('{"title": "Test Ticket"}')

        res = subprocess.run([
            str(CONFORMANCE), "rehydrate",
            "--root", str(self.root),
            "--ticket", "ticket-001",
            "--session-id", "test-session-123"
        ], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0)
        envelope = json.loads(res.stdout)
        self.assertEqual(envelope["schema"], "wellmanifest.session-recovery-rehydration/v1")
        self.assertEqual(envelope["ticketId"], "ticket-001")
        self.assertIn("SYSTEM_SESSION_REHYDRATION", envelope["rehydrationPrompt"])


if __name__ == "__main__":
    unittest.main()
