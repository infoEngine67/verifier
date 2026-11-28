# Easy SAT fragments as base cases for the constrained generator

## Hypothesis
The polynomial-time solvable fragments of SAT (2-SAT, Horn-SAT, XOR-SAT, renamable Horn, etc.) together with the still-NP-complete but structurally restricted variants (bounded-occurrence 3-SAT, planar 3-SAT) can be imported as permanent base cases and intermediate targets. Any construction tree that reduces a harder problem into one of these fragments yields, by composition, a residual-zero certificate for the source problem.

## Result
- Recorded the linear-time algorithms for 2-SAT (implication-graph SCCs) and Horn-SAT (unit propagation) as fixed, importable construction trees.
- Noted XOR-SAT (Gaussian elimination over GF(2)) and renamable Horn-SAT as additional polynomial-time signatures.
- Listed bounded-occurrence and planar restrictions as cheaper sources for reduction search: gadgets stay constant-size while NP-completeness is preserved.
- Observed that successful reductions into any of the base cases are immediately acceptable by the residual and become inhabitants of `TM2ComputableInPolyTime` after routine composition.
- Confirmed compatibility with the Levin schedule, residual pruning and external-certificate aborts already specified in the overnight meta-search package.

## Exact reproduce command
```bash
python3 verify.py
```
Expected output: a short JSON summary of the recorded fragments and their relationship to the prior packages.

## Scope
This package does **not** claim a polynomial-time algorithm for general SAT, nor that NP = P. It only records a library of easy targets and restricted sources that the constrained generator can exploit.

## Open obligations
- Explicit Lean terms for the SCC-based 2-SAT solver and the unit-propagation Horn-SAT solver remain to be written against the TM2 residual.
- A catalogue of concrete reduction gadgets from bounded-occurrence 3-SAT into these base cases can be added as further construction trees.
