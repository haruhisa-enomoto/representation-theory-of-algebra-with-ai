# Uniform projective Loewy length permanently closes dimension 16

Date: 2026-07-24T22:43:56+09:00
Agent: codex, with independent proof and scope audits by
`rank3_d22_theory_forecast` and `rank3_d22_cost_pilot`
Status: proved/agent

## Uniform-Loewy lemma

Let `A` be a finite-dimensional algebra whose indecomposable projective left
modules all have the same Loewy length `L`. Then every finitely generated
left `A`-module of finite projective dimension is projective.

Indeed, suppose `M` has finite projective dimension `d>0` and take its
minimal projective resolution. Its terminal differential is an injection

```text
f: Q_d -> Q_(d-1)
```

with image contained in `JQ_(d-1)`. The nonzero projective `Q_d` is a direct
sum of indecomposable projectives of Loewy length `L`, so
`J^(L-1)Q_d` is nonzero. But

```text
f(J^(L-1)Q_d)
  subset J^(L-1)f(Q_d)
  subset J^L Q_(d-1)
  =0,
```

contradicting injectivity. Thus no positive finite projective dimension can
occur. In particular, a nonsemisimple algebra with uniform projective
Loewy length has infinite global dimension.

## Application to the dimension-16 target

Let `A` be split basic over an arbitrary field, with exactly two simple
modules, `dim_k A=16`, and `det C(A)=-1`. Claim 15 reduces to

```text
C=[[3,4],[4,5]]
```

and arrow pairs `(2,2)`, `(2,3)`, and `(3,3)`, up to the established
symmetries. Claims 41 and 53 permanently close the first two arrow pairs.

For direct `(3,3)`, Claim 49 exhausts every finite-global-dimension
possibility by five radical-layer profiles and proves `J^5=0`. Its five
zero-tail cells are positively graded and already excluded. Claim 50 closes
the `G=(8,7)` and `G=(7,7)` nonzero-tail profiles and leaves only

```text
G=(8,6),       G=(8,5),       G=(7,6).
```

Claims 60 and 65 permanently close the latter two. In `G=(8,6)`, the
degree-four source-indexed layer is `(1,1)`. Hence both indecomposable left
projectives have nonzero fourth radical layer, while `J^5=0`; both have
Loewy length five, independently of the actual quadratic-kernel cell and
filtered tail. The uniform-Loewy lemma therefore gives infinite global
dimension throughout the complete `G=(8,6)` profile.

Every arrow pair and every finite-global-dimension profile is now excluded.
Consequently every algebra in the stated dimension-16 target has infinite
global dimension over its original field.

## Scope audit

Two independent audits checked the minimal-resolution injection, radical
power, module-side convention, degree-four source support, and the complete
Claim-49/50 profile partition. The proof uses no scalar extension and has no
restriction on characteristic.

The earlier Claim 112 remains a valid independent `GF(2)` computational
lower bound, but it is no longer a live search boundary.

## Canonical implications

- Add the uniform-projective-Loewy lemma as Claim 114.
- Add the complete arbitrary-field dimension-16 permanent closure as
  Claim 115.
- Remove dimension 16 from every future rank-two bounded-global-dimension
  search lane.
