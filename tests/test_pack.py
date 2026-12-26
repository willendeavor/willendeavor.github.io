import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from pack import POINTS, pdf, sheets  # noqa: E402


class PackTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sheets = sheets()

    def test_every_sheet_once(self):
        self.assertEqual(len({s["file"] for s in self.sheets}), 72)

    def test_pages_are_a4(self):
        for sheet in self.sheets:
            box = re.search(rb"/MediaBox \[0 0 ([\d.]+) ([\d.]+)\]", pdf(sheet))
            size = [round(float(n) / POINTS) for n in box.groups()]
            self.assertEqual(size, [210, 297] if sheet["way"] == "portrait" else [297, 210])

    def test_file_offsets_are_right(self):
        data = pdf(self.sheets[0])
        for number, place in enumerate(re.findall(rb"(\d{10}) 00000 n", data), 1):
            self.assertTrue(data[int(place):].startswith(b"%d 0 obj" % number))
