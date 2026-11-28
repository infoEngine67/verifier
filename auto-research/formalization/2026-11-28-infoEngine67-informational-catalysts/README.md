# Informational catalysts and compute enthalpy

## Hypothesis
An informational catalyst is a residual-zero construction tree that, once discovered and stored, permanently lowers the Levin complexity (compute enthalpy) of a family of subsequent problems. The overnight enumerator is already a search for such catalysts; the categorical generator library is their storage medium. Negative certificates act as anti-catalysts that raise enthalpy and prune.

## Result
- Defined compute enthalpy of a problem family as the Levin complexity \(Kt(\tau)=\ell(\tau)+\log t(\tau)\) of its shortest residual-zero tree.
- Recorded that a catalyst \(\gamma\) satisfies \(Kt(\gamma;\sigma)<Kt(\sigma)\) for many later trees \(\sigma\); storing \(\gamma\) in the generator library realises the reduction.
- Noted that easy-fragment solvers, algebraic rewrites, truncated-matrix invariants and generalised Cook–Levin maps are all catalysts once accepted by the residual.
- Observed that external certificates (ETH claims, NTIME-simulation bounds, homology killers) function as negative catalysts.
- Confirmed that the mechanism uses only the existing residual, Kleisli composition and overnight Levin schedule. No new axiom is required.

## Exact reproduce command
```bash
python3 verify.py
```
Expected output: a short JSON summary of the catalyst notion and its relationship to prior packages.

## Scope
This package does **not** claim a polynomial-time algorithm for general SAT. It only records the catalytic interpretation of reusable residual-zero trees.

## Open obligations
- Explicit enthalpy accounting inside the Levin enumerator (logging \(Kt\) before and after insertion of a new generator).
- Measurement of enthalpy drop on bounded-occurrence families after importing the 2-SAT/Horn base cases.
