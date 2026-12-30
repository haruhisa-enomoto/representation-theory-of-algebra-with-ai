# Thread: fac-minimal-polynomial

Status: dormant (owner status audit 2026-12-30; last work 2026-07-30)
Active mode: none (dormant)
Last updated: 2026-07-30T23:55:04+09:00 by Codex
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

The normal-module/quotient-closed-subcategory bijection and the
extreme-point description are inherited from the quotient-closure convex
geometry and the classical normalization theorem.  In finite
representation type every quotient-closed subcategory occurs.

An OP-style equality with the conormal polynomial is false.  The existing
certified `GF(2)` inward-`A_3` computation gives

```text
F_A(t)     = 1 + 6t + 11t^2 + 6t^3,
F_A^vee(t) = 1 + 6t + 10t^2 + 6t^3 + t^4.
```

The intrinsic organizing model is now exact.  Basic normal modules form the
Fac-independence simplicial complex `Delta_Fac(A)`, and quotient closure
identifies its faces bijectively with `L_Q(A)`.  Rooted-circuit supports are
its minimal nonfaces.  The shifted polynomial `F_A(1+u)` counts Boolean
intervals of `L_Q(A)` by rank, so its linear coefficient is the number of
covers and its full coefficient vector satisfies Kruskal--Katona.

In the distributive case `F_A` is the antichain polynomial of the unary
generation poset.  This gives the closed Nakayama formula

```text
F_A(t)=product_i(1+ell(P_i)t),
```

and proves the first class theorem for the live shape conjecture.

For a hereditary Dynkin algebra `kQ`, there is an exact
Coxeter-theoretic formula.  If `c` is adapted to the orientation and
`omega_c=sort_c(w_0)`, then `F_(kQ)(t)` is the upper-cover-degree
enumerator of Armstrong's `omega_c`-sorting order on the full Weyl group:

```text
F_(kQ)(t)=sum_(w in W_Q) t^udeg_c(w).
```

This is an effective finite formula and explains orientation dependence:
the orientation selects the commutation class of `omega_c`.  It is not an
enumerator over only the `c`-sortable elements, which instead index
torsion-theoretic subfamilies.

When a type-`A` orientation word gives a distributive sorting order,
the recent binary-tree classification of type-`A` middle orders turns
this into a closed product of rectangular antichain polynomials.  These
factors are Jacobi transforms, hence real-rooted; this proves the live
ultra-log-concavity conjecture for that larger class and includes the
outward-`A_3` fork as well as the equioriented comb.

The first global candidate is ultra-log-concavity of
`a_k/binom(N,k)`.  It holds on both sides of all nineteen algebras in the
existing certified `GF(2)` profile corpus, but remains open.  It is genuinely
representation-theoretic: a distributive abstract convex geometry already
has a nonunimodal extreme-basis polynomial.  Universal real-rootedness is
refuted by the `GF(2)` bowtie polynomial.

## Durable claims

Exact statements, statuses, and evidence for seven current claims are in
[`CLAIMS.md`](CLAIMS.md).

## Current opportunities

| ID | Question | Present leverage |
|---|---|---|
| O1 | Is `F_A` always ultra-log-concave? | Claims 2 and 4 prove the Nakayama and distributive type-`A` sorting-order cases; all 38 side profiles in the nineteen-algebra control corpus pass exactly.  Abstract convex geometries fail even unimodality, so a general proof must use module structure. |
| O2 | Which larger classes admit closed formulas? | Claim 3 gives an exact sorting-order formula for every hereditary Dynkin algebra, and Claim 4 gives a rectangular product for distributive type-`A` orientation words.  Classifying the remaining orientation words and extending the mechanism to nonhereditary representation-directed algebras are the next targets. |
| O3 | What module structure enforces coefficient shape? | The minimal nonfaces are rooted-circuit supports, with a unique generated root.  A local-to-global negative-dependence or injection mechanism is not yet known. |
| O4 | What controls normal/conormal asymmetry? | In Dynkin type, Claim 3 identifies it with the change from the `c_Q` sorting order to the opposite-orientation sorting order; Claim 5 gives the exact field-independent inward-`A_3` failure.  The bivariate `(level, extreme-size)` corpus can test finer asymmetry statistics. |
| O5 | Which Boolean-interval identities have representation-theoretic content? | Claim 1 identifies every Taylor coefficient at `t=1` with Boolean intervals of a fixed rank; the corresponding module interpretation uses simultaneous deletion of relative split projectives. |

## Corrections and durable obstructions

- The Fac-minimal polynomial is not the OP level polynomial expressed in
  different coordinates.  The former weights a normal module by its number
  of summands; the latter weights it by `|ind Fac(M)|`.
- Total normal/conormal equinumeracy, even if universal OP holds, does not
  imply equality by number of summands.  The inward-`A_3` witness already
  refutes that refinement.
