import copy
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SITE / "plugins"))
import catalogue_totals as totals  # noqa: E402

DATA = {"version": "1", "total": 1330, "original": 1000, "orders": [
    {"p": 2, "n": 3, "total": 5}, {"p": 2, "n": 4, "total": 7}, {"p": 3, "n": 3, "total": 1318}]}


class CheckTest(unittest.TestCase):
    def test_accepts_good_totals(self):
        self.assertEqual(totals.check(DATA), DATA)

    def test_saved_totals_are_good(self):
        totals.check(json.loads(totals.SAVED.read_text(encoding="utf-8")))

    def test_refuses_bad_totals(self):
        wrong_sum, text, too_many = (copy.deepcopy(DATA) for _ in range(3))
        wrong_sum["total"] += 1
        text["orders"][0]["total"] = "5"
        too_many["original"] = 5000
        for bad in (wrong_sum, text, too_many, {}, [], {**DATA, "orders": []}):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                totals.check(bad)

    def test_reads_a_file_and_refuses_a_page_that_is_not_json(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder, "totals.json")
            file.write_text(json.dumps(DATA))
            self.assertEqual(totals.fetch(file), DATA)
            file.write_text("<html>Not found</html>")
            with self.assertRaises(ValueError):
                totals.fetch(file)


class UnreachableTest(unittest.TestCase):
    def test_live_build_stops(self):
        with self.assertRaises(OSError):
            totals.read_totals("no/such/file.json", live=True)

    def test_preview_uses_the_saved_totals_and_warns(self):
        with self.assertLogs(totals.logger, "WARNING"):
            data = totals.read_totals("no/such/file.json", live=False)
        self.assertEqual(data, json.loads(totals.SAVED.read_text(encoding="utf-8")))


class WordsTest(unittest.TestCase):
    def test_numbers(self):
        known = totals.words(DATA)
        self.assertEqual([known[k] for k in ("total", "original", "later", "more-than")], ["1,330", "1,000", "330", "1,300"])
        self.assertIn("For p = 2, n runs from 3 to 4, with the most, 7, at n = 4. For p = 3", known["grid"])

    def test_more_than_is_less_than_a_round_total(self):
        self.assertEqual(totals.words({**DATA, "total": 7700})["more-than"], "7,600")

    def test_fills_in_text(self):
        self.assertEqual(totals.fill("{catalogue:total} of {them}", {"total": "9"}), "9 of {them}")
        with self.assertRaises(ValueError):
            totals.fill("{catalogue:totl}", {"total": "9"})


class PictureTest(unittest.TestCase):
    def test_svg_has_a_box_for_each_order(self):
        self.assertEqual(len(re.findall("<rect ", totals.svg(DATA))), 3)

    def test_every_character_can_be_drawn(self):
        self.assertLessEqual(set("0123456789,=p "), set(totals.GLYPHS))

    def test_link_preview_size(self):
        self.assertEqual(totals.png(DATA).size, (1200, 630))


if __name__ == "__main__":
    unittest.main()
