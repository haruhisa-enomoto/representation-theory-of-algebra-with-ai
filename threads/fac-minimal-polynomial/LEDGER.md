# Thread: fac-minimal-polynomial

Status: dormant (owner status audit 2026-12-30; legacy results 2026-12-31)
Active mode: none (dormant)
Last updated: 2026-12-31T17:59:29+09:00 by Codex
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Active state: none

## Owner direction

Study the generating polynomial of basic normal, equivalently Fac-minimal,
modules for a representation-finite algebra, graded by the number of
indecomposable direct summands.  Develop its structural meaning,
coefficient distribution, formulas in natural classes, and worthwhile
conjectures or obstructions.

This is a new theory-development thread.  It may use results and data from
the OP threads as inherited evidence, but it is not part of the parked
universal OP campaign and does not resume that campaign.

## Conventions

Unless a statement says otherwise, `A` is a representation-finite Artin
algebra and modules are right modules.  A basic module `M` is **normal**,
equivalently **Fac-minimal**, when

```text
X notin Fac(M/X)
```

for every indecomposable summand `X` of `M`, where `M/X` is the
complementary basic summand.  Put `nu(M)=|ind(add M)|` and define the
**Fac-minimal polynomial**

```text
F_A(t) = sum_[M basic normal] t^nu(M).
```

The zero module is included.  Under the normal-module classification of
quotient-closed subcategories,

```text
F_A(t) = sum_(C in L_Q(A)) t^|ex(C)|,
```

where `ex(C)` is the set of relative split projective indecomposables of
`C`.  Thus the exponent is the number of minimal generators, not the level
`|C|` used in the OP polynomial `R_Q(A;q)`.

The dual conormal polynomial is denoted `F_A^vee(t)`; standard duality gives
`F_A^vee(t)=F_(A^op)(t)`.

## Current theory map

**Ultra-log-concavity is false**, even for path algebras of Dynkin type
`A` over any field. For every fixed `k ≥ 4` a family of orientations
violates log-concavity of the counts divided by `binom(|ind A|,k)`.
[Claim 6](notes/2026-12-31-175828-ultra-log-concavity-fails-in-type-a.md) gives an explicit family at `k=4`.
This also rules out universal real-rootedness. It does not give a
failure of ordinary log-concavity. The [earlier positive finite
sample](../../results/fac-minimal-polynomial/existing_profile_shape_audit.md)
retains its stated scope.

Basic normal modules form a simplicial complex. Its faces correspond
to quotient-closed subcategories and its minimal nonfaces are rooted
circuit supports. Write `B_A(q,t) = Σ_C q^|C| t^|ex(C)|`. The coefficient
of `q^s u^r` in `B_A(q,1+u)` counts Boolean intervals of rank `r` with
top of size `s` (Claim 1). For every representation-finite Artin
algebra, [op-invariance:31](../op-invariance/CLAIMS.md#31-quotientsubmodule-equidistribution)
implies `B_A(q,1)=B_(A^op)(q,1)`.

For finite-dimensional string algebras of out-degree at most one over
any field, [Claim 5](notes/2026-12-31-175828-minimal-generators-at-each-level-for-string-algebras.md) factors `B_A` into terms
`1+t(q+...+q^i)`, including loops and cycles. Both summand polynomials
are real-rooted. At every threshold the number of conormal modules
with at least that many summands is at least the normal count. At each
level and rank there are at least as many Boolean intervals on the
submodule side. Both equalities hold throughout exactly in the absence
of incoming forks. The [inward three-vertex fork](notes/2026-07-30-222941-fac-independence-complex-and-ulc-frontier.md)
already separates normal from conormal summand counts.

In the distributive case the antichain model gives the Nakayama and
rectangular products (Claims 2 and 4). In hereditary type A the
quadratic coefficient is maximal exactly for orientations with no
interior source, and precisely these give `F_A(t)=∏_(i=1)^n(1+i t)`.
[Claim 7](notes/2026-12-31-175828-ultra-log-concavity-fails-in-type-a.md#the-quadratic-coefficient-in-any-orientation)
also gives the opposite difference at degree two and an interval
recurrence for arbitrary orientations and admissible relations.
For basic representation-directed algebras over algebraically closed
fields a [sorting formula](notes/2026-12-31-175828-ultra-log-concavity-fails-in-type-a.md#the-sorting-formula-beyond-hereditary-algebras)
uses the full Bruhat interval of the Auslander–Reiten word (Claim 3).

The December 31 proofs are constructing-agent results by Codex
`/root/fac`, without independent audit or owner check.

## Durable claims

See [CLAIMS.md](CLAIMS.md) for the current seven claims and evidence.

## Current opportunities

| ID | Question | Current scope |
|---|---|---|
| O2 | Which larger classes admit closed formulas? | Claim 3 gives the representation-directed extension. Claims 5 and 7 give products and orientation tests. |
| O3 | What module structure enforces coefficient shape? | The proof of Claim 6 isolates the obstruction from short central intervals with a single top. Claim 5 proves real-rootedness on both sides in its class. |
| O4 | What controls normal/conormal asymmetry? | Claim 5 determines the direction of all summand-count tails in its class. Claim 7 computes the quadratic difference on every hereditary line. |
| O5 | Which Boolean-interval identities have representation-theoretic content? | Claim 5 compares every rank at each top size in its class. |

## Corrections and durable obstructions

The Fac-minimal polynomial weights by the number of summands. The
quotient-closure level polynomial weights by the size of the generated
subcategory. Equal totals do not imply equal summand counts.
