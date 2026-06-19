#!/usr/bin/env python3
"""Thin wrapper for `python -m researchforge verify-claim-support`."""
from __future__ import annotations
import sys
from researchforge.cli import main
if __name__ == "__main__":
    raise SystemExit(main(["verify-claim-support", *sys.argv[1:]]))
