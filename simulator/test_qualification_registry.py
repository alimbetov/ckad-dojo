import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from bank import load_bank
from catalog import spring_seed
from qualification_registry import registry_snapshot

class QualificationRegistryTests(unittest.TestCase):
    def test_current_registry(self):
        java,_=load_bank()
        report=registry_snapshot(java,spring_seed())
        self.assertEqual(report["java"]["routed"],987)
        self.assertEqual(report["spring"]["routed"],535)
        self.assertEqual(report["spring"]["binding"],"600/600 full revision pins")
        self.assertEqual(report["java"]["admitted"],0)
        self.assertEqual(report["spring"]["admitted"],0)
    def test_missing_registry_fails_closed(self):
        with TemporaryDirectory() as tmp:
            report=registry_snapshot([{"id":"j"}],[{"id":"s"}],Path(tmp))
            for row in report.values():
                self.assertIn("BLOCKED",row["registry"])
                self.assertEqual(row["admitted"],0)
                self.assertIsNone(row["routed"])
