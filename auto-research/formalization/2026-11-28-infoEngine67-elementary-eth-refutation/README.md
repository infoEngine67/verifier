# Elementary refutation of the Exponential Time Hypothesis

## Hypothesis
An elementary, self-contained alternative proof of the refutation of ETH (Exponential Time Hypothesis) exists, as claimed in the November 2026 ECCC report by Noam Mazor and Rafael Pass, and discussed by John D. Cook. Such a proof can be recorded as a provisional external certificate for the residual generator, usable for pruning once independently verified.

## Result
- Recorded the existence of a claimed elementary refutation of ETH via a simple, self-contained argument (Mazor–Pass, ECCC TR26-347; Cook blog 28 November 2026).
- Noted that the argument is described as completely elementary and easier to follow than the original OpenAI/Anthropic constructions.
- Observed that, like prior ETH claims, it remains provisional: machine-checked Lean fragments exist for related statements, but full independent verification of the asymptotic claim is ongoing.
- Confirmed compatibility with the existing residual, Levin enumerator, and external-certificate cache. A verified elementary refutation would strengthen abort rules for any tree implying a 2^{Θ(n)} lower bound on 3-SAT without changing the polynomial signature.
- Listed the Cook blog and ECCC report as sources for potential generating morphisms once formalised.

## Exact reproduce command
```bash
python3 verify.py
```
Expected output: a short JSON summary of the elementary refutation claim and its status.

## Scope
This package does **not** claim that ETH is refuted, nor that a polynomial-time SAT solver exists. It only records the elementary argument as a provisional certificate source.

## Open obligations
- Independent verification or Lean formalisation of the Mazor–Pass argument.
- Integration of any extracted polynomial-time rewrites into the categorical generator library.
