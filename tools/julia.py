"""Draw the Julia set at the top of the Maths page.

    python tools/julia.py

This is the "seahorse dust" set from a 2019 script, in the site's colours. It needs numpy
(`pip install numpy`), which building the site doesn't.
"""

from pathlib import Path

import numpy as np
from PIL import Image

MATHS = Path(__file__).resolve().parent.parent / "content" / "images" / "maths"
C = complex(-0.75, 0.25)
ITERATIONS = 200
ESCAPE = 1000.0  # A large radius keeps the colours free of visible bands
# From points that escape at once to points that take longest. The first is the page's own background.
COLOURS = ["#08090c", "#0a0d1c", "#18226b", "#4d63dc", "#8ea6ff", "#ecebf5"]
STOPS = [0.0, 0.12, 0.34, 0.6, 0.8, 1.0]


def escape_times(z: np.ndarray, c: complex, iterations: int) -> np.ndarray:
    """How many steps of z -> z*z + c each point takes to escape, smoothed to a fraction of a step.

    Points that never escape get `iterations`.
    """
    times = np.full(z.shape, float(iterations))
    where = np.arange(z.size)  # Where each point still being followed sits in the picture
    z = z.ravel().copy()
    for step in range(iterations):
        z = z * z + c
        size = np.abs(z)
        gone = size > ESCAPE
        times.flat[where[gone]] = step + 1 - np.log2(np.log(size[gone]) / np.log(ESCAPE))
        z, where = z[~gone], where[~gone]
    return times


def draw(width: int, height: int, centre: complex, span: float) -> Image.Image:
    """The part of the set around `centre` that's `span` wide, drawn at twice the size and shrunk."""
    w, h = width * 2, height * 2
    x = centre.real + (np.arange(w) + 0.5 - w / 2) * span / w
    y = centre.imag + (np.arange(h) + 0.5 - h / 2) * span / w
    rows = [escape_times(x + 1j * part[:, None], C, ITERATIONS) for part in np.array_split(y, 16)]
    times = np.log(np.concatenate(rows))
    low, high = np.log(5.5), np.log(95)
    level = np.clip((times - low) / (high - low), 0, 1)
    rgb = np.array([[int(colour[i:i + 2], 16) for i in (1, 3, 5)] for colour in COLOURS])
    pixels = np.stack([np.interp(level, STOPS, rgb[:, i]) for i in range(3)], axis=-1)
    return Image.fromarray(pixels.round().astype("uint8")).resize((width, height), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    picture = draw(2400, 1100, 0, 4.1)
    picture.save(MATHS / "julia.webp", quality=84, method=6)
    # For link previews, which are 1200 by 630 and don't always show WebP
    picture.crop((153, 0, 2247, 1100)).resize((1200, 630), Image.Resampling.LANCZOS).save(MATHS / "share.jpg", quality=85)
