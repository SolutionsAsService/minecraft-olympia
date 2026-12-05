#!/usr/bin/env python3
"""Read the translated structure templates back from data/olympia/structure/*.nbt, check them and draw them (see shadwlib/translate.py).

    PYTHONPATH=<pylibs> py -3.10 tools/check_structures.py [--ascii] [--png]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import from_blueprint as fb  # noqa: E402
from shadwlib import translate  # noqa: E402

COLORS = {"marble_bricks": (222, 218, 208), "weathered_marble": (196, 200, 188), "cracked_marble": (208, 204, 196), "greek_mosaic": (70, 110, 170),
          "black_marble": (40, 38, 46), "white_marble": (240, 238, 232), "polished_marble": (232, 228, 222), "marble_tiles": (214, 208, 198),
          "doric_column": (236, 232, 224)}

if __name__ == "__main__":
    sys.exit(translate.check(fb, HERE.parent, sys.argv[1:], COLORS))
