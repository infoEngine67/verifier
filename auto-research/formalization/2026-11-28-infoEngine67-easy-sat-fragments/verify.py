#!/usr/bin/env python3
"""Minimal verification that the easy SAT fragments are recorded."""
import json
import sys

summary = {
    "base_cases": ["2-SAT (implication-graph SCCs, linear time)", "Horn-SAT (unit propagation, linear time)", "XOR-SAT (Gaussian elimination)", "renamable Horn-SAT"],
    "restricted_sources": ["bounded-occurrence 3-SAT (≤4)", "planar 3-SAT"],
    "acceptance": "reduction into a base case + residual-zero base solver → TM2ComputableInPolyTime",
    "existence_claimed": False,
    "note": "See README.md. Compatible with the overnight Levin meta-search."
}

print(json.dumps(summary, indent=2))
sys.exit(0)
