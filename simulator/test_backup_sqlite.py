import sqlite3
import tempfile
import unittest
from pathlib import Path
from backup_sqlite import backup

class BackupTests(unittest.TestCase):
    def test_online_snapshot_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            source=Path(d)/"source.db";dest=Path(d)/"backup.db"
            with sqlite3.connect(source) as db:
                db.execute("create table study (n integer)")
                db.execute("insert into study values (42)")
            db.close()
            backup(source,dest)
            with sqlite3.connect(dest) as copy:
                self.assertEqual(copy.execute("select n from study").fetchall(),[(42,)])
                self.assertEqual(copy.execute("pragma integrity_check").fetchone(),("ok",))
            copy.close()
            with self.assertRaises(FileExistsError):backup(source,dest)
            with self.assertRaises(FileNotFoundError):backup(Path(d)/"missing",Path(d)/"missing-copy")
