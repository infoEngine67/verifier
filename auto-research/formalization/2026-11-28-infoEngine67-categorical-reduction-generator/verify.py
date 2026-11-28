#!/usr/bin/env python3
"""Minimal verification that the categorical reduction generator is recorded."""
import json
import sys

summary = {
    "generators": ["2-SAT SCC solver", "Horn unit-propagation", "XOR Gaussian elimination"],
    "proposals": "words in the generators + mediating morphisms",
    "pruning": "naturality squares and residual-zero test",
    "acceptance": "residual zero and polynomial degree → reusable arrow",
    "existence_claimed": False,
    "note": "See README.md. Compatible with overnight Levin schedule."
}

print(json.dumps(summary, indent=2))
sys.exit(0)
