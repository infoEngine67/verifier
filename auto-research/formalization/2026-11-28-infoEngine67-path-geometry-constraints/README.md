# Path-length geometry and polynomial-time program-graph constraints

## Hypothesis
Inside the residual signature every polynomial-time construction tree realises accepting paths of length at most the bounding polynomial. Restricting the configuration graph (or any compute matrix derived from it) to the ball of that radius yields a finitary object whose topological or algebraic invariants can be used as additional pruning constraints. The same restriction can be imposed a priori on the program graphs examined by the Levin enumerator, so that only candidates already obeying the polynomial path-length bound are proposed.

## Result
- Recorded that residual-zero trees of degree \(d\) have configuration-graph diameter \(O(n^d)\); exponential machines are permitted diameter \(2^{\Theta(n)}\).
- Noted that the Boolean hypercube itself has diameter \(n\) and therefore does not separate the classes; separation lives in the auxiliary state tracked by the residual.
- Specified a compute-matrix constraint: form the adjacency matrix (or Laplacian) of the configuration graph truncated at the polynomial radius; any non-vanishing persistent-homology class, spectral gap, or rank deficiency inside that ball is stored as a killing certificate.
- Observed that the categorical generator can treat “path length \(\le p(n)\)” as a natural-transformation constraint, rejecting mediating morphisms that would force longer trajectories before residual evaluation.
- Confirmed compatibility with the existing overnight Levin schedule, Maxwell-demon cache and external-certificate aborts. No new axiom is required.

## Exact reproduce command
```bash
python3 verify.py
```
Expected output: a short JSON summary of the geometric constraints and their relationship to the residual.

## Scope
This package does **not** claim a polynomial-time algorithm for general SAT. It only records path-length geometry and matrix restrictions as pruning devices inside the already-defined polynomial signature.

## Open obligations
- Explicit extraction of truncated configuration matrices from TM2 machines.
- Empirical measurement of how many proposals are rejected by the matrix invariants before residual evaluation.
