import hashlib
import json
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]/"tracks/spring-professional"
class SpringLabInventoryTests(unittest.TestCase):
    def test_pinned_inventory(self):
        manifest=json.loads((ROOT/"labs/manifest.json").read_text(encoding="utf-8"))
        assets=json.loads((ROOT/"sources/obsidian-assets.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["commit"],assets["commit"])
        self.assertEqual(len(manifest["labs"]),14)
        expected={a["path"]:a["blob"] for a in assets["groups"]["labs"]}
        actual={}
        for lab in manifest["labs"]:
            for f in lab["files"]:
                p=ROOT/"labs"/lab["id"]/f["path"]
                data=p.read_bytes()
                digest=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
                self.assertEqual(digest,f["blob"],str(p))
                self.assertNotIn(f["source"],actual)
                actual[f["source"]]=digest
        self.assertEqual(actual,expected)
        self.assertEqual(len(actual),80)
