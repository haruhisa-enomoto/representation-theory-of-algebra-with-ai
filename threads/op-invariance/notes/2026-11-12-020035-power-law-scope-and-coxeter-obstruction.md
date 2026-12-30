# Scope of the covering power law and a Coxeter obstruction

Date: 2026-11-12T02:00:35+09:00
Agent: OpenAI assistant in pi
Status: handoff and route delimitation; universal OP remains open

## 1. Current mathematical position

Claims 34 and 35 remain the strongest current package. The power identity

```text
P_epsilon(m;q)=P_epsilon(1;q)^m,
```

for both closure shores, together with equality of the Perron roots would
resolve universal OP. It is unproved. The present note does not strengthen
any catalogued theorem and does not change the target.

A proposed `q`-adic amplification argument is invalid. Although every
non-Perron eigenvalue vanishes at `q=0`, its Puiseux valuation may be
positive and fractional. A weighted cycle containing both empty and
nonempty symbols realizes this possibility. Consequently one cannot assert
that the residual contribution to the period-`m` trace is divisible by
`q^m`. No such coefficient comparison is claimed.

## 2. The general reduced-word model does not imply the power law

The cyclic Coxeter setting of claims 17--19 supplies a second, more specific
obstruction. On the canonical 16-state reduced-word automaton of affine
`A2`, take the straight period `R=(0,1,2)`. Complete mask enumeration gives

```text
N_R(R;q)   = 1+q^3,
N_R(R^2;q) = 1+2q^3+q^6,
N_R(R^3;q) = 1+q^9.
```

The second polynomial accidentally equals the square of the first, but the
third does not equal its cube, which is `1+3q^3+3q^6+q^9`. The exact
recurrent-mask certificate and verifier are in
[the computation record](../../../results/op-invariance/cyclic_coxeter_power_obstruction.md).

This is not an OP counterexample and does not refute power multiplicativity
for the actual module categories in claim 34. It proves that a derivation
from reduced-word automaticity, finite propagation, or the general 0-Hecke
model alone cannot suffice. A successful argument must use additional
structure of categorical graded companions.

## 3. Live restricted question and disposable diagnostics

The next restricted question is whether actual finite graded module
categories satisfy a stronger grading-independence property: for a fixed
base algebra and period, the two closure profiles are independent of the
particular positive grading. Collapsing the grading modulo the period would
then give the power law. This is a question, not a theorem.

Disposable GF(2) probes in
`.research-scratch/op-invariance/power-law-followup-20261112/` motivate that
question. They include the seven-indecomposable algebra
`k(1 -> 2, x:2 -> 2)/(x^2)`, for which collective quotients are essential,
and the existing barbell presentation. In the tested periods and degree
choices, the computed profiles agreed with the corresponding powers and did
not change with the tested gradings. These are exploratory observations,
not durable computational evidence or a widened theorem. In particular, no
claim about categorical gradings is made for these explicit presentations.

The two precise alternatives remain:

1. prove power multiplicativity or grading independence for the actual
   categorical graded companions, using module-theoretic input excluded by
   the Coxeter obstruction; or
2. compare the non-Perron transfer factors directly.

Neither the general Coxeter model nor a `q`-adic valuation shortcut supplies
the missing step.

## Canonical implications

- Preserve the Coxeter obstruction as a route delimiter for the live power
  multiplicativity discriminator.
- Keep universal OP open and leave claims 34--35 unchanged.
- Do not promote the disposable grading-independence probes without a
  separate certified computation package.
