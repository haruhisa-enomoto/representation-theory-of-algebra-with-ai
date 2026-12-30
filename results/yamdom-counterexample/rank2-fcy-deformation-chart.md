# Closure of the rank-two fractional-CY deformation chart

Date: 2026-09-25T18:43:43+09:00. Agent: /root. Status: verified-computationally at the scope below.

All 65,536 presentations in the specified GF(2) quadratic relation-space
chart fail necessary conditions for a twisted 7/3-Calabi--Yau algebra of
global dimension at most four. This closes one chart, not all nonmonomial
two-simple algebras.

## Exact inputs

The quiver has two vertices, arrows a0,a1: v1->v2, and arrows
b0,b1,b2: v2->v1. Order the quadratic paths as

```
U=(a0b0,a0b1,a0b2,a1b0,a1b1,a1b2),
V=(b0a0,b0a1,b1a0,b1a1,b2a0,b2a1).
```

For the U relations, the pivots are indices (0,1,2,5), and each pivot
has an arbitrary binary tail in span(U3,U4). For the V relations,
the pivots are (1,3), and each pivot has an arbitrary binary tail in
span(V0,V2,V4,V5). Indices are zero-based. Thus the two independent
charts each have 2^8 choices. The case index is 256*r1_mask+r2_mask,
with tail bits filled by rows in the order displayed. Presentations are
counted, not isomorphism classes.

## Necessary tests and exact outcome

For a finite-global-dimension two-simple base, the Cartan determinant is
+1 or -1. If the Serre functor satisfies nu^3=[7] composed with restriction
by an algebra automorphism, determinants on K_0 force the automorphism
to fix the two simples. Thus the Coxeter matrix Phi=-C^(-1)C^T satisfies
Phi^3=1. The possibility Phi=1 would make C^T=-C, contradicting positive
diagonal entries. Hence trace(Phi)=-1. The identity

```
trace(Phi)=-2+(C12-C21)^2/det(C)
```

forces det(C)=1 and |C12-C21|=1.
For global dimension at most four, Darpö--Iyama's construction also forces
Hom(DLambda,Lambda)=0; the derivation is in
[the earlier uniform obstruction note](../../threads/yamdom-counterexample/notes/2026-08-07-174926-even-gldim-quadratic-monomial-fcy-obstruction.md).

| Outcome | Presentations |
| --- | ---: |
| Infinite: explicit quotient onto the unrestricted two-cycle algebra | 8,896 |
| Infinite: QPA finite-dimensionality test | 400 |
| Finite, failing the necessary Cartan condition | 50,748 |
| Finite, passing Cartan but with nonzero Hom(DLambda,Lambda) | 5,492 |
| Passing both necessary conditions | 0 |
| Total | 65,536 |

The first infinitude witness sends a_i to alpha_i*a and b_j to beta_j*b,
where alpha and beta are nonzero binary vectors and all relations vanish
in the unrestricted two-cycle path algebra. QPA's missing Cartan value
accounts for the other 400 cases. Its backend returns this value only for
an infinite algebra or a nonadmissible finite quotient. A finite quotient
by these homogeneous quadratic relations is necessarily admissible, so
these 400 cases are infinite. The verifier now asserts infinite
dimensionality explicitly at this branch.

## Engine and regeneration

Engine: source-faithful QPA Python binding, qpa-rust 0.1.0. Field: GF(2).
Right modules; products in traversal order. QPA constructs the quotient
algebras, projectives, injectives, Cartan matrices, and four Hom spaces.
Python generates the presentations and the explicit two-cycle witnesses.
There is no randomness. The complete run used 256 consecutive batches of
256 cases under a 3 GiB address-space guard and a 45-second per-batch
limit. Every batch finished with exit code zero; no limit was hit.

Regenerate the aggregate record from the repository root:

```
uv run python experiments/yamdom-counterexample/rank2-fcy-deformation-python-qpa/verify_chart.py --output data/yamdom-counterexample/rank2-fcy-deformation-chart.json
```

The JSON records the complete range, counts, empty survivor list, engine
version, and sample two-cycle quotient witnesses. The original batched
aggregate has the same mathematical scope and counts as this direct
invocation; elapsed time is not a reproducibility invariant.

This screen does not compute global dimension for rejected presentations.
It proves that none can simultaneously have global dimension at most four
and the required twisted 7/3-CY property. It does not rule out unrelated
rigid modules over their trivial extensions.
