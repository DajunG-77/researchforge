#!/usr/bin/env python3
"""Thin wrapper for `python -m researchforge hypothesis`."""

from __future__ import annotations

import sys

from researchforge.cli import main

if __name__ == "__main__":
    raise SystemExit(main(["hypothesis", *sys.argv[1:]]))
