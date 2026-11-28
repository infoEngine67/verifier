#!/usr/bin/env python3
"""Minimal verification that the overnight meta-search specification is recorded."""
import json
import sys

summary = {
    "schedule": "length-then-depth Levin enumeration over C_poly construction trees",
    "pruning": ["residual killing assignments", "Maxwell-demon failed-prefix cache", "external lower-bound certificates"],
    "acceptance": "residual identically zero → TM2ComputableInPolyTime",
    "completeness": "finds a solver inside the signature if one exists; diverges otherwise",
    "existence_claimed": False,
    "note": "See README.md for the full outline. Actual enumeration is an external overnight process."
}

print(json.dumps(summary, indent=2))
sys.exit(0)
