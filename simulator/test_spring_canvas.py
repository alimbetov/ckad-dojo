import unittest
from spring_library import SpringLibrary
from spring_canvas import validate

class SpringCanvasTests(unittest.TestCase):
    def test_import_and_render(self):
        lib=SpringLibrary()
        self.assertEqual(len(lib.canvas.maps),17)
        self.assertEqual(sum(len(m['nodes']) for m in lib.canvas.maps.values()),310)
        self.assertEqual(sum(len(m['edges']) for m in lib.canvas.maps.values()),288)
        for mid,m in lib.canvas.maps.items():
            self.assertEqual(len(validate(m)),len(m["nodes"]))
            page=lib.render("/spring/library/map/"+mid)
            self.assertIn("<svg",page)
            self.assertIn("Node details",page)
            self.assertIn('href="#node-',page)
            self.assertNotIn("<script",page)
    def test_unknown(self):
        with self.assertRaises(KeyError):SpringLibrary().render("/spring/library/map/../")
