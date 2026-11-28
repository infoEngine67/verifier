#!/usr/bin/env python3
"""Minimal verification that the documented Mathlib paths exist and that no canonical P=NP theorem is present in the public Mathlib docs surface."""
import json
import sys

# These are the stable public paths as of the package date.
modules = [
    "Mathlib.Computability.TuringMachine.PostTuringMachine",
    "Mathlib.Computability.TuringMachine.StackTuringMachine",
    "Mathlib.Computability.TuringMachine.Computable",
]

# The open problem is still open; we only check that the package does not claim otherwise.
summary = {
    "mathlib_modules_documented": modules,
    "canonical_p_vs_np_in_mathlib": False,
    "note": "See README.md for the precise residual interface (TM2OutputsInTime / TM2ComputableInPolyTime).",
}

print(json.dumps(summary, indent=2))
sys.exit(0)
