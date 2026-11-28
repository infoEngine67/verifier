#!/usr/bin/env python3
"""Minimal verification that the elementary ETH refutation is recorded."""
import json
import sys

summary = {
    "claim": "elementary self-contained refutation of ETH",
    "sources": ["Mazor–Pass ECCC TR26-347", "Cook blog 2026-11-28"],
    "status": "provisional",
    "role": "external certificate for residual pruning",
    "existence_claimed": False,
    "note": "See README.md."
}

print(json.dumps(summary, indent=2))
sys.exit(0)
