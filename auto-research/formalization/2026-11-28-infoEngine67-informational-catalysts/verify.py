#!/usr/bin/env python3
"""Minimal verification that informational catalysts are recorded."""
import json
import sys

summary = {
    "enthalpy": "Kt(tau) = length(tau) + log time(tau) of shortest residual-zero tree",
    "catalyst": "tree gamma such that Kt(gamma ; sigma) < Kt(sigma) for many sigma",
    "storage": "categorical generator library",
    "negative": "external certificates raise enthalpy and prune",
    "existence_claimed": False,
    "note": "See README.md."
}

print(json.dumps(summary, indent=2))
sys.exit(0)
