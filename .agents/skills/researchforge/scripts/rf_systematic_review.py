#!/usr/bin/env python3
"""Systematic review starts with network search and screening."""
from __future__ import annotations
import sys
from researchforge.cli import main
if __name__ == "__main__":
    raise SystemExit(main(["search", *sys.argv[1:]]))
