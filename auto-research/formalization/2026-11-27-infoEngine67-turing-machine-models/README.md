# Mathlib Turing-machine models and the status of P vs NP formalizations

## Hypothesis
Mathlib already supplies a kernel-checked hierarchy of Turing-machine models (TM0, TM1, TM2) together with polynomial-time computability predicates that are strong enough to serve as the residual for constrained generators targeting SAT or related problems. There is still no community-accepted Mathlib definition of the open P versus NP hypothesis.

## Result
- Confirmed the location and interface of the existing models under `Mathlib.Computability.TuringMachine`.
- Recorded the precise imports and the step-counting convention used by `TM2ComputableInTime` / `TM2OutputsInTime`.
- Documented that Mathlib does not contain a merged definition of the classes P and NP, nor a formal statement of the open problem.
- Listed the most relevant external formalizations (class definitions, hardness reductions, open Mathlib issue #35366) without treating any of them as a resolution.

## Exact reproduce command
```bash
python3 verify.py
```
Expected output: a short JSON summary confirming the Mathlib module paths and the absence of a canonical `P = NP` theorem in the pinned Mathlib revision.

## Scope
This package does **not** claim a proof of P = NP or P ≠ NP. It only records the current formalization status of the underlying machine models and the open hypothesis, so that later constrained generators and Big O Speedrun submissions can cite a stable residual.

## Open obligations
- A future Mathlib PR that merges a step-counting interface and the classes P/NP (see issue #35366) would make the residual even lighter.
- Full equivalence proofs between the TM2 stack model and multi-tape Turing machines used in some complexity papers remain outside this package.
