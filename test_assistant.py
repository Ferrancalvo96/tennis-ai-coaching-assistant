import unittest
from assistant import draft
class Tests(unittest.TestCase):
    def test_priority(self):
        self.assertIn("tactical",draft(dict(technical=70,tactical=40,physical=60,mental=60)))
    def test_invalid(self):
        with self.assertRaises(ValueError): draft({})
