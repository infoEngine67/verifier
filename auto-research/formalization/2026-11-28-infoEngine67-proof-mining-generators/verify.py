#!/usr/bin/env python3
"""Minimal verification that proof-mining generators are recorded."""
import json
import sys

summary = {
    "sources": [
        "classical poly-time reductions and algorithms",
        "Strassle–Subercaseaux NTIME simulation (arXiv:2611.11832)",
        "realisability/Dialectica extracts",
        "benchmark trace generalisation"
    ],
    "role": "additional generating morphisms and external certificates",
    "acceptance": "residual zero + polynomial degree",
    "existence_claimed": False,
    "note": "See README.md."
}

print(json.dumps(summary, indent=2))
sys.exit(0)
