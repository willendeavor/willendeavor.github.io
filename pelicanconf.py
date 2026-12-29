"""Settings for local preview. publishconf.py adds what only the live site needs."""

import os
import re

SITENAME = "Wilbur Halford"
AUTHOR = SITENAME
SITEURL = ""
TIMEZONE = "Europe/London"
DEFAULT_LANG = "en-gb"
DEFAULT_DATE_FORMAT = "%d %B %Y"

PATH = "content"
OUTPUT_PATH = "output"
THEME = "theme"
DELETE_OUTPUT_DIRECTORY = True
OUTPUT_RETENTION = ["fusion-catalogue"]  # The preview's copy, from tools/catalogue.py

# Dated articles, one folder per category. Everything else is a page.
ARTICLE_PATHS = ["calligraphy", "code", "maths"]
PAGE_PATHS = ["pages"]
STATIC_PATHS = ["images", "pdfs"]
USE_FOLDER_AS_CATEGORY = True

# Addresses come from file names, so rewording a title never breaks a link.
SLUGIFY_SOURCE = "basename"
ARTICLE_URL = "{category}/{slug}/"
ARTICLE_SAVE_AS = "{category}/{slug}/index.html"
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"
CATEGORY_URL = "{slug}/"
CATEGORY_SAVE_AS = "{slug}/index.html"

# Pages Pelican makes by default that this site doesn't use. The home page is content/pages/home.md.
DIRECT_TEMPLATES = []
AUTHOR_SAVE_AS = ""
TAG_SAVE_AS = ""
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None


def sections(html):
    """Split a write-up at its h2 headings, so the theme can set each heading beside its text.

    Returns whatever comes before the first heading, then a list of (heading, body) pairs.
    """
    intro, *rest = re.split(r"<h2[^>]*>(.*?)</h2>", html, flags=re.DOTALL)
    return intro, list(zip(rest[::2], rest[1::2]))


def pairs(text):
    """Read a field such as "Version = 0.6.4; Built with = Godot" as a list of pairs."""
    return [tuple(part.strip() for part in item.split("=", 1)) for item in text.split(";") if item.strip()]


# The catalogue's numbers, for {catalogue:total} and the grid picture: see plugins/catalogue_totals.py.
PLUGIN_PATHS = ["plugins"]
PLUGINS = ["catalogue_totals"]
CATALOGUE_TOTALS = os.environ.get("CATALOGUE_TOTALS", "https://willendeavor.github.io/fusion-catalogue/data/totals.json")

JINJA_FILTERS = {"sections": sections, "pairs": pairs}

# Used by the theme.
SECTIONS = {
    "code": {"title": "Code", "intro": "On this page you'll find my coding projects that are actually worth mentioning. Even with AI I'm slow and very picky about what I consider to be projects that are actually something. Hopefully more to come though."},
    "maths": {"title": "Maths"},
    "calligraphy": {"title": "Calligraphy"},
}
NAV = [
    ("Code", "code/"),
    ("Maths", "maths/"),
    ("Calligraphy", "calligraphy/"),
    ("Small Fusion Systems", "fusion-catalogue/"),  # Published from its own repo, which has a copy of this menu
    ("Resources", "resources/"),
    ("About", "about/"),
    ("Now", "now/"),
]
GITHUB_URL = "https://github.com/willendeavor"
CONTACT_EMAIL = "wilburhalford@gmail.com"  # Only for the site, so it's fine to be public
GOATCOUNTER = ""  # Set in publishconf.py, so previews aren't counted
