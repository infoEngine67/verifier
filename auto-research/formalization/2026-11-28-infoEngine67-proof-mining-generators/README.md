# Proof mining and NTIME-simulation results as generators

## Hypothesis
Complexity-theory proofs (polynomial-time reductions, fine-grained algorithms, realisability extracts) and the November 2026 NTIME-to-DTIME simulation of Strassle–Subercaseaux can be mined as additional generating morphisms and external certificates for the constrained residual search. Each mined proof yields a construction tree that the categorical generator can compose; the residual remains the sole acceptance condition.

## Result
- Recorded classical reductions and algorithms (SCC, unit propagation, Gaussian elimination, blossom, low-treewidth, ANF sparsification) as importable generators.
- Noted the Strassle–Subercaseaux theorem (arXiv:2611.11832): the OpenAI/Anthropic claims imply \(\mathrm{NTIME}(t)\subseteq\mathrm{DTIME}(2^{O(t\log t)})\). The generalised Cook–Levin reductions are polynomial-time morphisms and can be added to the generator library; the simulation bound itself is an external abort certificate.
- Observed that realisability or Dialectica extraction from classical existence proofs produces candidate trees that the residual can check directly.
- Confirmed that all of the above stay inside the existing polynomial residual, Kleisli organisation and overnight Levin schedule. No new axiom is required.
- Listed benchmark-driven trace generalisation (SAT Competition / SATLIB easy instances) as a further practical source of morphisms and killing assignments.

## Exact reproduce command
```bash
python3 verify.py
```
Expected output: a short JSON summary of the mined sources and their status.

## Scope
This package does **not** claim a polynomial-time algorithm for general SAT, nor that the ETH claims are verified. It only records additional proposal languages and certificates for the residual search.

## Open obligations
- Concrete Lean imports of selected textbook reductions and of the generalised Cook–Levin maps.
- Empirical count of how many proposals are rejected by residual or naturality before acceptance.
