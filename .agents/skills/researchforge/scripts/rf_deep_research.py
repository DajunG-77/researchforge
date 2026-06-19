#!/usr/bin/env python3
"""Deep research currently routes to network-capable quick scan."""
from __future__ import annotations
import sys
from researchforge.cli import main
if __name__ == "__main__":
    raise SystemExit(main(["search", *sys.argv[1:]]))
