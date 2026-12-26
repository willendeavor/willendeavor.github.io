import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
try:
    import numpy as np
    from julia import C, ESCAPE, escape_times
except ImportError:
    np = None


def steps(z, c, iterations):
    """The plain way: follow one point until it escapes."""
    for step in range(iterations):
        z = z * z + c
        if abs(z) > ESCAPE:
            return step + 1
    return iterations


@unittest.skipUnless(np, "needs numpy")
class EscapeTimesTest(unittest.TestCase):
    def test_points_that_stay_put_never_escape(self):
        self.assertEqual(escape_times(np.array([[0j, 1 + 0j]]), 0, 50).tolist(), [[50.0, 50.0]])

    def test_matches_following_each_point_by_itself(self):
        grid = np.linspace(-2, 2, 23) + 1j * np.linspace(-1, 1, 11)[:, None]
        times = escape_times(grid, C, 200)
        for place, z in np.ndenumerate(grid):
            # The smoothed time is at most one step earlier than the whole number
            whole = steps(complex(z), C, 200)
            self.assertLessEqual(times[place], whole)
            self.assertGreaterEqual(times[place], whole - 1.01)

    def test_original_points_are_unchanged(self):
        grid = np.array([[2 + 0j]])
        escape_times(grid, C, 10)
        self.assertEqual(grid[0, 0], 2 + 0j)
