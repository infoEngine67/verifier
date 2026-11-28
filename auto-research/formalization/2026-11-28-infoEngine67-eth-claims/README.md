# October 2026 ETH-refutation claims as provisional certificates

## Hypothesis
The deterministic subexponential counting algorithms claimed by OpenAI and Anthropic in late October 2026 (Lean-checked at slightly weaker but still \(2^{o(n)}\) bounds) can be recorded as provisional external abort certificates for the constrained generator. They do not yet yield polynomial-time construction trees, but once independently verified they prune any search that would contradict the claimed exponents.

## Result
- Recorded the OpenAI bound \((n+m)^{O_k(1)}2^{O_k(n\log\log n/\sqrt{\log n})}\) and the Anthropic bound as candidate external certificates.
- Noted that independent review (Impagliazzo–Paturi–Williams) is still in progress and that concrete constant analyses show the algorithms remain slower than brute force until astronomically large \(n\).
- Observed that acceptance by the residual still requires a polynomial-degree construction tree; the claimed algorithms are exponential and therefore live only in the external-certificate cache of the overnight meta-search.
- Confirmed that the current residual (polynomial-time signature) continues to emit only degree-2 (or similarly low-degree) trees on the easy fragments; further compression inside the present axioms has not been observed.

## Exact reproduce command
```bash
python3 verify.py
```
Expected output: a short JSON summary of the recorded claims and their status relative to the residual.

## Scope
This package does **not** assert that ETH is false, nor that a polynomial-time SAT solver exists. It only registers the claims as provisional pruning rules pending independent verification of the Lean terms.

## Open obligations
- Import of the actual Lean developments (once publicly stable) as machine-checked abort predicates.
- Empirical measurement of the residual’s best degree on bounded-occurrence and planar families.
