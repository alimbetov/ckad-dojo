"""Apply narrowly scoped compatibility edits to a disposable lab checkout.
Original tracked files remain pinned to Obsidian in Git. Run only once per lab checkout.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EDITS = json.loads("{\"DATA-B01\":[[\"src/main/java/lab/DataJpaLab.java\",\"factory.setAnnotatedClasses(Author.class, Book.class);\",\"factory.setPackagesToScan(\\\"lab\\\");\"]],\"SPRING-MVC-B02\":[[\"src/test/java/lab/mvc/rest/CatalogRestClientTest.java\",\"void getForEntityExposesStatusHeadersAndBody() {\",\"void getForEntityExposesStatusHeadersAndBody() {\\n        HttpHeaders headers = new HttpHeaders();\\n        headers.setETag(\\\"\\\\\\\"catalog-42\\\\\\\"\\\");\"],[\"src/test/java/lab/mvc/rest/CatalogRestClientTest.java\",\").header(HttpHeaders.ETAG, \\\"\\\\\\\"catalog-42\\\\\\\"\\\"));\",\").headers(headers));\"],[\"src/test/java/lab/mvc/rest/CatalogRestClientTest.java\",\".header(HttpHeaders.LOCATION, \\\"/catalog/101\\\")\",\".location(java.net.URI.create(\\\"/catalog/101\\\"))\"]]}")

def prepare(lab):
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    pinned = next(x for x in manifest["labs"] if x["id"] == lab)
    expected = {f["path"]: f["blob"] for f in pinned["files"]}
    updated = {}
    for path, old, new in EDITS.get(lab, []):
        p = ROOT / lab / path
        if path not in updated:
            raw = p.read_bytes()
            digest = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
            if digest != expected[path]:
                raise ValueError(f"Source provenance mismatch: {path}")
            updated[path] = raw.decode("utf-8")
        if updated[path].count(old) != 1:
            raise ValueError(f"Unexpected patch anchor: {path}")
        updated[path] = updated[path].replace(old, new, 1)
    for path, value in updated.items():
        p = ROOT / lab / path
        p.write_bytes(value.encode("utf-8"))
        print(f"Applied compatibility overlay: {lab}/{path}; sha256={hashlib.sha256(p.read_bytes()).hexdigest()}")

if __name__ == "__main__":
    prepare(sys.argv[1])
