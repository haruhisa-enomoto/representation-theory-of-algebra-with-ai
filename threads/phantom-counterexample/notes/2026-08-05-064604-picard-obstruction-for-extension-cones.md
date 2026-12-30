# Picard obstruction for the first relation-dense extension cones

Date: 2026-08-05T06:46:04+09:00
Agent: codex

## Status and conclusion

The statements below are `proved/agent`.  Put

```text
Q=P(O_X(F)),       R=P(O_X(2F)),
```

where `P` is left projection to Mattoo's model of the Krah phantom.  Their
cross-Ext vectors are

```text
dim Ext^*(Q,R)=(0,12,426,774,360),
dim Ext^*(R,Q)=(0,36,657,1161,540).                    (1)
```

Every nonzero `alpha in Ext^1(Q,R)` therefore defines a genuinely new
nonnegative brick of finite self-Ext amplitude

```text
R -> E_alpha -> Q ->^(alpha) R[1].                    (2)
```

This does not yield the finite formal hull required by the unperiodized
Extension route.  If `C` is the integral Cartier curve in `|-3F|`, then
`E_alpha` is the projection of a rank-two vector bundle on `C`.  The full
ten-dimensional scalar tangent space of `Pic^0(C)` survives projection and
integrates, so the completed Maurer--Cartan algebra of `E_alpha` is
infinite-dimensional.

The argument also obstructs cones induced by actual vector-bundle
extensions on this fixed curve.  It does not cover arbitrary projected
cross classes, higher-degree cones, torsion complexes, or other supports.

## 1. Exact cross-Ext calculation

Order the exceptional block as

```text
A=O(-2F), B=O(-F), C_j=O(-D_j), O=O_X.
```

Its nonidentity arrow weights, all in raw Ext degree two, are

```text
A->B:3, A->C_j:5, A->O:6,
B->C_j:2, B->O:3, C_j->O:1.
```

The endpoint tables from P22 give the following weighted path counts.  In
the direction `Q->R`, the only nonzero differential is

```text
C^15 -> H^2(O(F))=C^3.                                (3)
```

It is surjective: after Serre duality it is multiplication by the nonzero
section defining `C in |-3F|`, between line-bundle section spaces on the
integral surface.  Thus its kernel has dimension twelve.  All remaining
terms are separated by projection-filtration and raw cohomological degree,
and the path counts are

```text
degree 2: 60+366=426,
degree 3: 60+714=774,
degree 4: 360.
```

In the reverse direction the ambient term vanishes and the corresponding
counts are

```text
degree 1: 36,
degree 2: 30+627=657,
degree 3: 30+1131=1161,
degree 4: 540.
```

This proves (1).  Both alternating sums vanish, as required by
`K_0(P)=0`.  Mattoo's exceptional collection and projection spectral
sequence are in arXiv:2510.26107v1,
`Arxiv-10.29.25-Submission.tex` lines 101--156 and 268--319.

## 2. The extension is a nonnegative brick

P22 gives

```text
Ext^*(Q,Q)=(1,10,216,387,180),
Ext^*(R,R)=(1,55,1296,2322,1080).
```

All four pairwise Hom spaces vanish in negative degrees, both cross
degree-zero spaces vanish, and the two diagonal endomorphism spaces are
`C`.  The degree-zero differential in the two-cell endomorphism complex of
(2) is

```text
C direct-sum C -> Ext^1(Q,R),
(lambda,mu) |-> (mu-lambda)alpha.
```

For `alpha!=0` its kernel is the diagonal scalar, and there is no negative
boundary.  Hence

```text
Hom(E_alpha,E_alpha[n])=0 for n<0,
End(E_alpha)=C.                                        (4)
```

Finite amplitude follows because `E_alpha` is perfect on the smooth
projective surface and the phantom is admissible.

## 3. Curve realization

Mattoo proves that `|-3F|` has a unique reduced irreducible member; it may be
singular, so write `j:C->X` for this integral Cartier curve.  Its arithmetic
genus is ten.  These facts are at arXiv:2510.26107v1,
`Arxiv-10.29.25-Submission.tex` lines 685--724.  Put

```text
M=O_C(-F),       N_(C/X)=O_C(C)=M^3.
```

The defining section gives

```text
0 -> O(F)  -> O(-2F) -> j_*M^2 -> 0,
0 -> O(2F) -> O(-F)  -> j_*M   -> 0.
```

Projection kills the middle terms, hence

```text
P(j_*M^2)=Q[1],       P(j_*M)=R[1].                   (5)
```

Moreover,

```text
Ext_C^1(M^2,M)=H^1(C,M^(-1))=C^12.
```

The normal summand in `Ext_X^1(j_*M^2,j_*M)` is
`H^0(C,M^(-1) tensor N_(C/X))=H^0(C,M^2)=0`.  Comparison
with (1) shows that every `alpha` is induced by an intrinsic extension

```text
0 -> M -> V_alpha -> M^2 -> 0,
E_alpha=P(j_*V_alpha)[-1].                             (6)
```

## 4. Scalar Picard directions survive projection

For every vector bundle `V` on `C`, the scalar map

```text
H^1(C,O_C) -> Ext_P^1(P(j_*V),P(j_*V))                (7)
```

is injective.  In Mattoo's projection spectral sequence, an incoming first
differential to the intrinsic group `Ext_C^1(V,V)` factors through a locally
free exceptional object.  The Cartier Koszul grading puts every such
composition in the normal summand `Hom_C(V,V tensor N_(C/X))`, disjoint from
the intrinsic Cech-degree-one summand.  A possible higher differential into
total degree one would need a length-`r` exceptional path of raw degree `r`,
whereas the degree-two exceptional arrows force raw degree at least
`2r-1>r`.  Thus the intrinsic scalar classes survive.  In characteristic
zero, trace divided by `rank(V)` splits the scalar inclusion.

Since `h^1(C,O_C)=10`, tensoring by `L in Pic^0(C)` integrates (7) to an
actual ten-dimensional deformation family.  The generalized Jacobian of
the integral curve is smooth over `C`, so its completed local ring is
`C[[x_1,...,x_10]]`.  A finite-dimensional local algebra has nilpotent
maximal ideal and cannot map to this reduced power-series ring with nonzero
tangent map.  Applying this to (6) proves

```text
dim H^0(RHom(E_alpha,E_alpha)^!)=infinity.             (8)
```

## Canonical implications

- Record (2) as a new family of bounded nonnegative phantom bricks, not as
  an Extension-Conjecture counterexample.
- Close all such cones arising from actual vector-bundle extensions on the
  fixed curve `C`: their positive-dimensional Picard family survives
  projection.
- Do not infer an exact self-Ext vector for `E_alpha` from the first
  two-cell filtration page; `m_3(alpha,-,alpha)` can change its first two
  dimensions.  The Picard obstruction is independent of that higher-product
  issue.
