import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageCms

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from images import LARGE, THUMB, make_copies, prepare  # noqa: E402

ORIENTATION, GPS = 0x0112, 0x8825


def size_of(path):
    with Image.open(path) as image:
        return image.size


class ImagesTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def photo(self, size=(3000, 1500), orientation=1):
        """A JPEG with a GPS location, a camera name and a comment, like one from a phone."""
        exif = Image.Exif()
        exif[ORIENTATION] = orientation
        exif[0x010F] = "SecretCamera"
        exif.get_ifd(GPS)[1] = "N"
        exif.get_ifd(GPS)[2] = (51.0, 30.0, 0.0)
        path = self.folder / "photo.jpg"
        Image.new("RGB", size, "tan").save(path, exif=exif, comment=b"SecretComment")
        return path

    def test_copies_have_no_metadata(self):
        original = self.photo()
        with Image.open(original) as before:
            self.assertTrue(before.getexif().get_ifd(GPS))  # The test photo really has a location
        for path in make_copies(original, "piece", self.folder / "out"):
            with Image.open(path) as copy:
                self.assertFalse(copy.getexif())
                self.assertNotIn("comment", copy.info)
                self.assertNotIn("icc_profile", copy.info)
            self.assertNotIn(b"Secret", path.read_bytes())

    def test_sizes(self):
        large, thumb = make_copies(self.photo(), "piece", self.folder / "out")
        self.assertEqual((large.name, thumb.name), ("piece.jpg", "piece-thumb.jpg"))
        self.assertEqual(size_of(large), (LARGE, LARGE // 2))
        self.assertEqual(size_of(thumb), (THUMB, THUMB // 2))

    def test_small_images_are_not_enlarged(self):
        for path in make_copies(self.photo(size=(300, 200)), "piece", self.folder / "out"):
            self.assertEqual(size_of(path), (300, 200))

    def test_sideways_photo_is_turned_upright(self):
        with Image.open(self.photo(size=(300, 200), orientation=6)) as original:
            self.assertEqual(prepare(original).size, (200, 300))

    def test_transparent_scan_gets_a_white_background(self):
        self.assertEqual(prepare(Image.new("RGBA", (10, 10), (0, 0, 0, 0))).getpixel((5, 5)), (255, 255, 255))

    def test_greyscale_scan_becomes_rgb(self):
        clean = prepare(Image.new("L", (10, 10), 120))
        self.assertEqual((clean.mode, clean.getpixel((5, 5))), ("RGB", (120, 120, 120)))

    def test_colour_profile_is_applied_then_dropped(self):
        original = Image.new("RGB", (10, 10), (180, 60, 40))
        original.info["icc_profile"] = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
        clean = prepare(original)
        self.assertNotIn("icc_profile", clean.info)
        for got, want in zip(clean.getpixel((5, 5)), (180, 60, 40)):
            self.assertAlmostEqual(got, want, delta=2)


if __name__ == "__main__":
    unittest.main()
