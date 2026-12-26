import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pelicanconf import pairs, sections  # noqa: E402


class SectionsTest(unittest.TestCase):
    def test_splits_at_each_heading(self):
        html = '<p>Start</p>\n<h2 id="a">One</h2>\n<p>1</p>\n<h2>Two</h2>\n<p>2</p>'
        self.assertEqual(sections(html), ("<p>Start</p>\n", [("One", "\n<p>1</p>\n"), ("Two", "\n<p>2</p>")]))

    def test_no_headings(self):
        self.assertEqual(sections("<p>Only text</p>"), ("<p>Only text</p>", []))

    def test_smaller_headings_stay_in_the_body(self):
        self.assertEqual(sections("<h2>One</h2><h3>Inside</h3>"), ("", [("One", "<h3>Inside</h3>")]))


class PairsTest(unittest.TestCase):
    def test_reads_pairs(self):
        self.assertEqual(pairs("Version = 0.6.4; Built with = Godot;"), [("Version", "0.6.4"), ("Built with", "Godot")])

    def test_value_can_contain_an_equals_sign(self):
        self.assertEqual(pairs("Sum = 1 + 1 = 2"), [("Sum", "1 + 1 = 2")])
