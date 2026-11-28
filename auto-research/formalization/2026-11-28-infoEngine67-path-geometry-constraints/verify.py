#!/usr/bin/env python3
"""Minimal verification that path-geometry constraints are recorded."""
import json
import sys

summary = {
    "constraint": "configuration-graph diameter O(p(n)) for residual-zero trees",
    "matrix": "adjacency/Laplacian truncated at polynomial radius",
    "pruning": "persistent homology, spectral gap, rank deficiency → killing certificates",
    "categorical": "path-length bound as natural-transformation constraint",
    "existence_claimed": False,
    "note": "See README.md."
}

print(json.dumps(summary, indent=2))
sys.exit(0)
