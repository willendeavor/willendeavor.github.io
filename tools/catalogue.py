"""Put the fusion catalogue into the local preview, so that its tab works.

The live catalogue is published from its own repo. This builds a copy of it with links that stay in the preview:

    .venv\\Scripts\\python tools\\catalogue.py [folder of the public fusion-catalogue repo]
"""

import os
import shutil
import subprocess
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
repo = Path(sys.argv[1] if len(sys.argv) > 1 else SITE.parents[1] / "fusion-catalogue-public").resolve()
subprocess.run([sys.executable, "tools/build_site.py"], cwd=repo, env={**os.environ, "SITE": ""}, check=True)
target = SITE / "output" / "fusion-catalogue"
shutil.rmtree(target, ignore_errors=True)
shutil.copytree(repo / "site", target)
