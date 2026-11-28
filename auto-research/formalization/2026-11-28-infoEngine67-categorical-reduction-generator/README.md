# Categorical generation and a complexity-reduction generator

## Hypothesis
The Kleisli category already used for effectful polynomial morphisms can be treated as a generator of complexity reductions. Base-case solvers (2-SAT SCCs, Horn unit propagation, XOR Gaussian elimination) become generating morphisms; the overnight Levin search enumerates composites and natural transformations. Universal properties prune the search before the residual is called, and every accepted composite is a reusable arrow that lowers the effective degree of later problems.

## Result
- Recorded the easy-fragment solvers as a set of generating morphisms of \(\mathbf{C}_{\mathrm{poly}}\) (or its Kleisli category over the residual monad).
- Specified a complexity-reduction generator: propose words in the generators, test existence of a mediating morphism into a base case, reject on failure of a naturality square or on non-zero residual, accept otherwise.
- Noted that successful arrows are stored once and may be used as new generators, so the library of reductions grows monotonically.
- Confirmed that the procedure stays inside the existing polynomial residual and the overnight meta-search schedule; no change of axiom is required.
- Observed that the same organisation applies to algebraic rewrites (ANF sparsification, low-rank contraction, GF(2) pivots) once they are imported as additional generators.

## Exact reproduce command
```bash
python3 verify.py
```
Expected output: a short JSON summary of the generator and its relationship to prior packages.

## Scope
This package does **not** claim a polynomial-time algorithm for general SAT. It only records a categorical organisation of the search for complexity-reducing morphisms.

## Open obligations
- Explicit Lean terms for the generating morphisms and for the mediating-morphism test remain to be written.
- Empirical measurement of how many proposals are rejected by universal properties before residual evaluation.
