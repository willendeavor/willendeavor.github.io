"""Pelican plugin: the numbers of the Small Fusion Systems catalogue, read from the catalogue itself.

The catalogue publishes data/totals.json. This reads it at the start of a build and
- fills in {catalogue:total}, {catalogue:original} and so on in the Markdown files (see words),
- draws the grid of totals, as an SVG for the pages and a PNG for link previews.
"""

import json
import logging
import re
import urllib.request
from http.client import HTTPException
from math import log
from pathlib import Path

from markdown.extensions import Extension
from markdown.preprocessors import Preprocessor
from PIL import Image, ImageChops, ImageDraw
from pelican import signals

HERE = Path(__file__).parent
SAVED = HERE / "totals.json"  # The last totals that were read, committed with the site
logger = logging.getLogger(__name__)


################################ Reading the totals ################################

def check(data):
    """Return the totals if they make sense, and raise ValueError if not."""
    try:
        total, original, orders = data["total"], data["original"], data["orders"]
        numbers = [total, original, *(o[k] for o in orders for k in ("p", "n", "total"))]
    except (KeyError, TypeError) as error:
        raise ValueError(f"the totals have no {error}") from error
    if not orders or any(type(x) is not int or x < 1 for x in numbers):
        raise ValueError("the totals are not all positive whole numbers")
    if sum(o["total"] for o in orders) != total or original > total:
        raise ValueError("the totals do not add up")
    return data


def fetch(source):
    """The totals at an address, or in a file."""
    if str(source).startswith("https://"):
        with urllib.request.urlopen(source, timeout=15) as response:
            return check(json.load(response))
    return check(json.loads(Path(source).read_text(encoding="utf-8")))


def when_unreachable(problem, saved, live):
    """What to build with when the catalogue's totals can't be read.

    problem   the error, such as no connection, or totals that do not add up
    saved     the totals from the last build that could read them. They may be out of date
    live      True for the published site, False for a preview on this PC

    The live build stops, which leaves the last published version up. A preview carries on with the saved totals.
    """
    if live:
        raise problem
    logger.warning("Using the saved totals, because the catalogue's could not be read: %s", problem)
    return saved


def read_totals(source, live):
    try:
        data = fetch(source)
    except (OSError, HTTPException, ValueError) as problem:
        return when_unreachable(problem, check(json.loads(SAVED.read_text(encoding="utf-8"))), live)
    if not live and data != json.loads(SAVED.read_text(encoding="utf-8")):
        SAVED.write_text(json.dumps(data) + "\n", encoding="utf-8", newline="\n")
    return data


################################ Filling in the text ################################

def words(data):
    """What can be written as {catalogue:name} in a Markdown file."""
    def run(p):
        most = max((o for o in data["orders"] if o["p"] == p), key=lambda o: o["total"])
        n = [o["n"] for o in data["orders"] if o["p"] == p]
        return f"For p = {p}, n runs from {min(n)} to {max(n)}, with the most, {most['total']:,}, at n = {most['n']}"

    return {
        "total": f"{data['total']:,}",
        "original": f"{data['original']:,}",
        "later": f"{data['total'] - data['original']:,}",
        "more-than": f"{(data['total'] - 1) // 100 * 100:,}",  # For "more than 7,600"
        "grid": "A grid of how many fusion systems the catalogue has for groups of order p to the n. "
                + ". ".join(run(p) for p in sorted({o["p"] for o in data["orders"]})),
    }


def fill(text, known):
    def word(match):
        if match[1] not in known:
            raise ValueError(f"{match[0]} is not one of {', '.join(known)}")
        return known[match[1]]
    return re.sub(r"\{catalogue:([^}]*)\}", word, text)


class Fill(Extension, Preprocessor):
    """Runs before Markdown reads the fields at the top of a file, so it works there too."""

    def __init__(self, known):
        super().__init__()
        self.known = known

    def extendMarkdown(self, md):
        md.preprocessors.register(self, "catalogue_totals", 100)

    def run(self, lines):
        return [fill(line, self.known) for line in lines]


################################ Drawing the grid ################################

# The outlines of Computer Modern, which the site's other diagrams use: [width, path], 1000 units to the em.
# "^3" is a small 3, for an exponent.
GLYPHS = json.loads((HERE / "glyphs.json").read_text(encoding="utf-8")) | {" ": [278, ""]}
TEXT, SOFT, BLUE, LOW, NIGHT = "#ecebf5", "#a9abbc", "#8ea6ff", "#161a2b", "#07080b"
COLUMN, ROW, CELL, CORNER, LABELS, HEAD, FONT, GAP = 46.0, 24.5, (43.8, 22.2), 2.5, 23.0, 16.0, 10.0, 4.0


def mix(a, b, part):
    """part of colour a, and the rest of b."""
    channels = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x * part + y * (1 - part)):02x}" for x, y in zip(channels(a), channels(b)))


def layout(data):
    """The size of the grid, its boxes (x, y, colour) and its characters (glyph, x, y, size, colour), in points."""
    primes, ns = sorted({o["p"] for o in data["orders"]}), [o["n"] for o in data["orders"]]
    exponents = range(min(ns), max(ns) + 1)
    most, boxes, letters = max(o["total"] for o in data["orders"]), [], []

    def put(characters, x, y, colour, align):
        """characters are (glyph, size, how far it is raised)."""
        x -= align * sum(GLYPHS[c][0] * size / 1000 for c, size, _ in characters)
        for c, size, up in characters:
            if c != " ":
                letters.append((c, x, y - up, size, colour))
            x += GLYPHS[c][0] * size / 1000

    middle = lambda p: LABELS + GAP + COLUMN * primes.index(p) + CELL[0] / 2
    down = lambda n: HEAD + GAP + ROW * (n - exponents[0]) + CELL[1] / 2
    for p in primes:
        put([(c, FONT, 0) for c in f"p = {p}"], middle(p), GAP + 6.5, SOFT, 0.5)
    for n in exponents:
        put([("p", FONT, 0)] + [("^" + c, 7, 3.6) for c in str(n)], LABELS - 5, down(n) + 2.2, SOFT, 1)
    for o in data["orders"]:
        shade = max(0.0, min(1.0, log(o["total"] / 4) / log(max(most, 5) / 4)))  # By logarithm, so that 5 and 1,318 can both be seen
        boxes.append((middle(o["p"]) - CELL[0] / 2, down(o["n"]) - CELL[1] / 2, mix(BLUE, LOW, shade)))
        put([(c, FONT, 0) for c in f"{o['total']:,}"], middle(o["p"]), down(o["n"]) + 3.3, NIGHT if shade > 0.62 else TEXT, 0.5)
    return (LABELS + COLUMN * len(primes) + 2 * GAP - 2, HEAD + ROW * len(exponents) + 2 * GAP - 2), boxes, letters


def svg(data):
    (width, height), boxes, letters = layout(data)
    name = {c: f"g{i}" for i, c in enumerate(dict.fromkeys(c for c, *_ in letters))}
    lines = [f'<path id="{i}" d="{GLYPHS[c][1]}"/>' for c, i in name.items()]
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:g}pt" height="{height:g}pt" viewBox="0 0 {width:g} {height:g}">', "<defs>", *lines, "</defs>"]
    lines += [f'<rect x="{x:.2f}" y="{y:.2f}" width="{CELL[0]}" height="{CELL[1]}" rx="{CORNER}" fill="{colour}"/>' for x, y, colour in boxes]
    lines += [f'<use href="#{name[c]}" transform="translate({x:.2f} {y:.2f}) scale({size / 1000:g} {-size / 1000:g})" fill="{colour}"/>' for c, x, y, size, colour in letters]
    return "\n".join(lines + ["</svg>", ""])


def contours(path):
    """The outline of a glyph as polygons, with each curve as 12 straight lines."""
    found, tokens = [], re.findall(r"[A-Za-z]|-?\d+(?:\.\d+)?", path)
    command, x, y, handle, i = "", 0.0, 0.0, None, 0
    size = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Z": 0}
    while i < len(tokens):
        if tokens[i].isalpha():
            command, i = tokens[i], i + 1
        v = [float(t) for t in tokens[i:i + size[command]]]
        i += size[command]
        if command == "M":
            found.append([(v[0], v[1])])
        elif command in "LHV":
            found[-1].append((v[0] if command != "V" else x, v[-1] if command != "H" else y))
        elif command in "CS":
            a = (v[0], v[1]) if command == "C" else (2 * x - handle[0], 2 * y - handle[1]) if handle else (x, y)
            b, end = (v[-4], v[-3]), (v[-2], v[-1])
            for k in range(1, 13):
                t, s = k / 12, 1 - k / 12
                found[-1].append(tuple(s ** 3 * q0 + 3 * s * s * t * q1 + 3 * s * t * t * q2 + t ** 3 * q3 for q0, q1, q2, q3 in zip((x, y), a, b, end)))
        handle = b if command in "CS" else None
        x, y = found[-1][-1] if command != "Z" else found[-1][0]
    return found


def png(data, size=(1200, 630), margin=23, finer=3):
    """The grid in the middle of a picture for link previews. It is drawn larger and then reduced, for smooth edges."""
    (width, height), boxes, letters = layout(data)
    scale = min((size[1] - 2 * margin) / height, (size[0] - 2 * margin) / width) * finer
    left, top = (size[0] * finer - width * scale) / 2, (size[1] * finer - height * scale) / 2
    picture = Image.new("RGB", (size[0] * finer, size[1] * finer), NIGHT)
    draw = ImageDraw.Draw(picture)
    for x, y, colour in boxes:
        x, y = left + x * scale, top + y * scale
        draw.rounded_rectangle((x, y, x + CELL[0] * scale, y + CELL[1] * scale), CORNER * scale, colour)
    for c, x, y, points, colour in letters:
        k, x, y = points / 1000 * scale, left + x * scale, top + y * scale
        corner, box = (int(x - k * 100), int(y - k * 800)), (int(k * 1100), int(k * 1100))
        mask = Image.new("1", box)
        for polygon in contours(GLYPHS[c][1]):  # A contour inside another one is a hole
            part = Image.new("1", box)
            ImageDraw.Draw(part).polygon([(x + a * k - corner[0], y - b * k - corner[1]) for a, b in polygon], fill=1)
            mask = ImageChops.logical_xor(mask, part)
        picture.paste(colour, corner, mask)
    return picture.resize(size, Image.LANCZOS).quantize(255)


################################ In a build ################################

def start(pelican):
    settings = pelican.settings
    data = read_totals(settings["CATALOGUE_TOTALS"], live=bool(settings["SITEURL"]))
    settings["CATALOGUE_DATA"] = data
    markdown = settings["MARKDOWN"]
    kept = [e for e in markdown.get("extensions", []) if type(e).__name__ != "Fill"]  # A preview keeps its settings when it rebuilds
    settings["MARKDOWN"] = {**markdown, "extensions": [*kept, Fill(words(data))]}
    print(f"Small Fusion Systems: {data['total']:,} fusion systems, version {data.get('version', 'unknown')}")


def draw_pictures(pelican):
    folder = Path(pelican.settings["OUTPUT_PATH"], "images", "code")
    folder.mkdir(parents=True, exist_ok=True)
    data = pelican.settings["CATALOGUE_DATA"]
    (folder / "fusion-systems-library.svg").write_text(svg(data), encoding="utf-8", newline="\n")
    png(data).save(folder / "fusion-systems-share.png", optimize=True)


def register():
    signals.initialized.connect(start)
    signals.finalized.connect(draw_pictures)
