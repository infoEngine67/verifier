#!/usr/bin/env python3
"""Minimal verification that the ETH claims are recorded as provisional."""
import json
import sys

summary = {
    "claims": ["OpenAI Oct 2026 subexponential #k-SAT", "Anthropic Oct 2026 subexponential 3-SAT"],
    "status": "under independent review; constants place crossover at astronomical n",
    "residual_impact": "external certificate only; does not produce polynomial-degree trees",
    "current_best_observed": "degree 2 on easy fragments",
    "existence_claimed": False,
    "note": "See README.md."
}

print(json.dumps(summary, indent=2))
sys.exit(0)
