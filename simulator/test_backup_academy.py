import unittest
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from backup_academy import publish,FILES

class AcademyBackupTests(unittest.TestCase):
    def test_complete_restore_and_tamper_rejection(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp);live=root/"live";live.mkdir()
            for name in FILES:
                with sqlite3.connect(live/name) as db:
                    if name==FILES[1]:
                        db.execute("create table practice(id text)")
                        db.execute("insert into practice values('spring')")
                    else:
                        db.execute("create table attempt(form integer)")
                        db.execute("insert into attempt values(?)",(32 if name==FILES[2] else 1,))
                db.close()
            snap=publish(live,root/"snapshot")
            restored=publish(snap,root/"restored",True)
            self.assertEqual(sorted(p.name for p in restored.iterdir()),sorted(FILES))
            with self.assertRaises(FileExistsError):publish(snap,restored,True)
            (snap/FILES[0]).write_bytes(b"bad")
            with self.assertRaises(ValueError):publish(snap,root/"failed",True)
            self.assertFalse((root/"failed").exists())
