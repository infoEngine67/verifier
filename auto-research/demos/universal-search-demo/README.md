# Finite Levin-search demonstration

This directory contains a minimal, finite illustration of the universal-search idea used by the overnight meta-search.

## What it does
- Enumerates short construction trees (words over the alphabet `{id, unit, scc}`).
- Applies a toy residual that accepts only trees containing a known base-case solver (`unit` or `scc`) on a handful of tiny 2-CNF instances.
- Stops at the first residual-zero tree or after a one-second budget.

## What it does not do
- It does not search the space of all Turing machines.
- It does not claim to decide whether a polynomial-time SAT solver exists.
- It is only a didactic skeleton of the schedule already specified in the overnight-meta-search package.

## Run
```bash
python3 levin_demo.py
```

## Relation to the fork
The full constrained generator, residual, categorical library and external certificates live in the packages under `auto-research/formalization/` on the fork
https://github.com/infoEngine67/verifier/tree/formalization-turing-machine-models
