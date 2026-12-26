"""Settings for the live site: pelicanconf.py plus the real address and visitor counts."""

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: E402, F403

SITEURL = "https://willendeavor.github.io"
GOATCOUNTER = "wilburhalford"  # The GoatCounter site code
