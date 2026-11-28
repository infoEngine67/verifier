# Complexity theory for the constrained polynomial-time generator

## Hypothesis
The standard notions of NP-completeness and polynomial-time many-one reductions can be expressed entirely inside the polynomial-time fragment already recorded in the Turing-machine and Kleisli packages. A single total solver for one NP-complete problem then yields, by Kleisli composition of the verified reductions, a polynomial-time algorithm for every problem in NP.

## Result
- Recorded the constructive content of NP-completeness: membership in NP plus a polynomial-time reduction from a known complete problem.
- Noted that every textbook reduction (Cook–Levin, SAT to 3-SAT, 3-SAT to Clique, etc.) is a morphism of \(\mathbf{C}_{\mathrm{poly}}\) (or of its Kleisli category) and therefore inhabits `TM2ComputableInPolyTime`.
- Observed that the collapse \(\mathrm{NP}\subseteq\mathrm{P}\) is exactly Kleisli composition of those morphisms with a total solver; the composite construction tree is the certificate.

## Exact reproduce command
```bash
python3 verify.py
```
Expected output: a short JSON summary of the recorded notions and their relationship to the existing Mathlib residual.

## Scope
This package does **not** claim that P = NP, nor that any particular reduction has already been formalised in Lean. It only records the complexity-theoretic bookkeeping that turns a single polynomial-time solver into a collapse, expressed in the language of the two preceding packages.

## Open obligations
- Full Lean formalisations of the classic reductions at the level of explicit `TM2ComputableInPolyTime` terms remain to be written.
- The precise polynomial bounds arising from gadget reductions can be computed automatically from the construction trees once those trees are supplied.
