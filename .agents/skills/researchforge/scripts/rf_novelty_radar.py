#!/usr/bin/env python3
"""Novelty-radar mode currently routes through gap generation."""
from __future__ import annotations
import sys
from researchforge.cli import main
if __name__ == "__main__":
    raise SystemExit(main(["gap", *sys.argv[1:]]))
