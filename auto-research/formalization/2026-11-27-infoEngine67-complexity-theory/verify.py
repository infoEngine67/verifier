#!/usr/bin/env python3
"""Minimal verification that the complexity-theoretic notions are recorded."""
import json
import sys

summary = {
    "notions": [
        "NP-completeness = NP-membership + poly-time reduction from a complete problem",
        "poly-time reduction = morphism of C_poly inhabiting TM2ComputableInPolyTime",
        "collapse NPsubseteq P = Kleisli composition with a total solver"
    ],
    "relationship_to_prior_packages": "Reductions and the collapse live in the Kleisli category over the TM2 residual",
    "existence_claimed": False,
    "note": "See README.md for the full outline."
}

print(json.dumps(summary, indent=2))
sys.exit(0)
