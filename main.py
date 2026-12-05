# Entry program for the make.fun "Sum up 5 December's world news in one
# image" bounty (Python 3, standard library only). The image is the
# entry.png beside this file — drawn by make_image.py from that day's
# reported news — and this program simply copies it to /output/entry.png,
# byte for byte, so both of the grader's runs write identical bytes.
# No network, no inputs, nothing read from outside this repository.
#
# Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil
from pathlib import Path

here = Path(__file__).parent
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(here / "entry.png", out_dir / "entry.png")
