# Overnight meta-search for polynomial-time construction trees

## Hypothesis
An optimized Levin universal search over the construction trees of the polynomial-time signature \(\mathbf{C}_{\mathrm{poly}}\) (or its Kleisli category), equipped with residual-zero pruning and external-certificate abort conditions, will either emit a machine-checkable polynomial-time solver for a chosen NP-complete problem or exhaustively certify that none exists inside a given finite fragment of the signature. The search is designed to run unattended overnight on modest hardware.

## Result
- Specified a length-then-depth Levin schedule restricted to polynomial-time primitives.
- Added residual-guided pruning (killing assignments) and Maxwell-demon-style finite caches of failed prefixes.
- Incorporated external abort certificates (verified super-polynomial lower bounds, multiplicity obstructions, VP ≠ VNP Lean terms once accepted) as immediate signature-wide filters.
- Noted that the acceptance condition remains exactly residual-zero, so any emitted tree inhabits `TM2ComputableInPolyTime` after routine decoding.
- Observed that the procedure is complete for the signature: if a solver exists it is found after finitely many steps; if none exists the search diverges, which itself becomes evidence once a fragment is exhausted.

## Exact reproduce command
```bash
python3 verify.py
```
Expected output: a short JSON summary of the search schedule, pruning rules and relationship to the prior packages. (The actual overnight enumeration is an external process that consumes this specification.)

## Scope
This package does **not** claim that the search will resolve P versus NP, nor that a polynomial-time solver exists. It only records a concrete, resumable enumeration strategy whose success or exhaustion is meaningful relative to the Turing-machine, Kleisli and complexity-theory residuals already on the fork.

## Open obligations
- A reference implementation (Python or Lean tactic) that checkpoints the frontier and the killing cache remains to be written.
- Integration of newly verified external certificates (e.g., the November 2026 VP ≠ VNP developments) as live abort conditions.
