#!/usr/bin/env python3
"""Method-map mode currently starts from paper graph construction."""
from __future__ import annotations
import sys
from researchforge.cli import main
if __name__ == "__main__":
    raise SystemExit(main(["litgraph", *sys.argv[1:]]))
