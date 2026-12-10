import unittest
from spring_library import SpringLibrary
from spring_canvas import validate

class SpringCanvasTests(unittest.TestCase):
    def test_import_and_render(self):
        lib=SpringLibrary()
        self.assertGreaterEqual(len(lib.canvas.maps),5)
        for mid,m in lib.canvas.maps.items():
            self.assertEqual(len(validate(m)),len(m["nodes"]))
            page=lib.render("/spring/library/map/"+mid)
            self.assertIn("<svg",page)
            self.assertIn("Node details",page)
            self.assertIn('href="#node-',page)
            self.assertNotIn("<script",page)
    def test_unknown(self):
        with self.assertRaises(KeyError):SpringLibrary().render("/spring/library/map/../")
