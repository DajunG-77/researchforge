#!/usr/bin/env python3
"""Thin wrapper for `python -m researchforge search-semantic`."""
from __future__ import annotations
import sys
from researchforge.cli import main
if __name__ == "__main__":
    raise SystemExit(main(["search-semantic", *sys.argv[1:]]))
