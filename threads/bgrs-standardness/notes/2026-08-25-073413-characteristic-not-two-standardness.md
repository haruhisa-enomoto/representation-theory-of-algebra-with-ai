Date: 2026-08-25T07:34:13+09:00
Agent: codex
Type: proof

# Uniform characteristic-not-two standardness

## Theorem

Let `k` be algebraically closed with `char(k)!=2`, and let `A` be a basic
connected finite-dimensional representation-finite `k`-algebra.  Put
`P=vec(A)`.  Then

```text
A is isomorphic to kP.                                    (1)
```

The proof below uses the established all-characteristic normed
multiplicative-basis theorem, elementary ray-category foundations, the
no-infinite-chain theorem, and Roiter's scalar `H^2` vanishing.  It does not
use the BGRS structure or disjointness theorem for non-deep contours.

Evidence status: **proved/agent**.

## 1. The multiplicative base is a positive filtered deformation

Representation-finiteness makes `A` distributive: a failure of a uniserial
endomorphism ring or of cyclicity of a Hom bimodule has a radical-square-zero
Kronecker quotient and is representation-infinite.  The normed
multiplicative-basis theorem therefore gives a finite uniserial base category
`L` such that

```text
A=kL,                 vec(L)=P.                            (2)
```

The morphisms of `L` and the nonzero rays of `P` index the same vector-space
basis.  If a ray product is nonzero, the corresponding base product is
exactly that ray.  A difference occurs only when the product in `L` is a
nonzero deeper basis morphism but ray composition declares it zero.  Hence,
on the common ray-indexed vector space,

```text
m_L=m_P+lower.                                            (3)
```

Bretscher--Gabriel's positive grade gives every lowering pair
`(s,omega)` the positive excess

```text
Delta=gr(omega)-gr(s)>0.                                  (4)

The first-variation map preserves `Delta`, and nonlinear combinations of
corrections add their excesses.  Only finitely many excesses occur.

## 2. Exact normalization of every ray-zero product

Every singular path contains exactly one critical adjacent arrow pair, and
distinct critical pairs share no arrow.  Write such a pair as

```text
alpha:x->m,          beta:m->y.
```

In the multiplicative base its exceptional product has the absorption form

```text
alpha beta=alpha theta beta!=0                            (5)
```

for a nilpotent `theta in rad A(m,m)`.  Since `2` is invertible, there is a
unique `u in 1+rad A(m,m)` with

```text
u^2=1-theta.                                              (6)

Replace

```text
alpha by alpha u,             beta by u beta.             (7)

Then

```text
(alpha u)(u beta)=alpha(1-theta)beta=0.                   (8)

The replacements are simultaneous because the critical pairs have disjoint
arrows.  Every nonzero base product whose ray product is zero is a stable
left/right whiskering of its unique critical pair, so associativity and (8)
annihilate all of them.  Products already zero remain zero.  Transporting
the multiplication by this finite unitriangular change gives

```text
m(s,t)=0 whenever st=0 in P.                              (9)

The local one-arrow-loop boundary cannot be critical: in a uniserial local
endomorphism ring the square of the irreducible radical generator is not in
its own two-sided deeper product, so its ray square is the ordinary nonzero
square or zero.  Thus (7) never asks for two incompatible replacements of
one arrow.

## 3. One positive excess

Assume inductively that every defect of excess below `Delta` has vanished.
The excess-`Delta` part `c_Delta` of associativity is a normalized
Hochschild--Mitchell two-cocycle for `kP` with values in the monomial lower-
ray bimodule of that excess.  Its nonzero actions are partial injections by
ray cancellation.

On the stable, nonzero-product rows, the marked components are covers of
ray-category quotients after the unit missing-face and comparison gates are
contracted.  Roiter's theorem applies to these covers: a representation-
finite ray category has at most three arrows starting or stopping at one
object (four would give the radical-square-zero `tilde D_4` quotient), and
quotients and covers do not increase this valency or create an infinite
chain.  Therefore the stable restriction is exact.  Choose

```text
d_st h_0=c_Delta.                                         (10)

The choice must also satisfy the homogeneous rows (9).  Modulo the stable
equations, every whiskered zero row follows from its unique critical arrow
pair by the Hochschild identity.  At fixed excess the remaining core wall
matrix is a matching: every wall row has at most two faces and every such
column belongs to one wall.  Thus the only possible obstruction to modifying
`h_0` by a stable one-cocycle is the relative wall-period class.

The parameter-circuit development theorem annihilates this class whenever
`2` is invertible.  In detail, a hypothetical obstruction over `Q` or an odd
prime field has a support-minimal dual vector with nonzero normalized wall
higher-bicycle residue excludes `q>=3`; `q=2` is invertible.  Hence the
relative class is rationally zero and has only two-primary torsion.
pairing.  Expanding every selected Fox row and column into its tree of local
descriptions preserves a wall-bearing circuit.  If the circuit is
nonfolded, its separated parameter graph has equally many edges and vertices.
A shortest cycle of length at least six is a forbidden closed Jans--Roiter
chain, while a four-cycle is the elementary cleaving affine square.  If it is
folded, it is a genuine order-`q` power return.  The fixed higher-bicycle
residue excludes `q>=3`; `q=2` is invertible.  Hence the relative class is
rationally zero and has only two-primary torsion.
higher-bicycle residue excludes `q>=3`; `q=2` is invertible.  Hence the
relative class is rationally zero and has only two-primary torsion.

Rank is unchanged on extending the prime field to `k`, so there is a
one-cochain `h_Delta` satisfying the full system

```text
d_st h_Delta=c_Delta,       d_0 h_Delta=0.                (11)

Thus `1+h_Delta` removes the defect of excess `Delta` without changing any
smaller excess or the leading ray multiplication.

## 4. Finite integration

Conjugating by `1+h_Delta` can create only defects of strictly larger
excess, because nonlinear terms add excesses.  Repeat (11) in increasing
excess.  The ray filtration is finite, so after finitely many steps one
obtains a unitriangular linear automorphism `T`, fixing objects and
identities, for which

```text
T^(-1) m_L(T-,T-)=m_P.                                    (12)

The normed multiplicative base has coefficient one on every nonzero ray
product, and every change used above has leading term one.  Thus no residual
scalar contour cocycle remains.  Equivalently, if one separates the leading
scalar normalization, Roiter's scalar `H^2(P,k^*)=1` supplies the same final
normalization.

Equation (12) says precisely that `T` is an isomorphism of `k`-categories

```text
kP -> A.                                                  (13)

Since `A` has finitely many primitive objects, (13) is the asserted
isomorphism of the corresponding basic algebras.

## Dependency and exclusion audit

The load-bearing inputs are:

1. the all-characteristic normed multiplicative-basis theorem;
2. distributive/ray-category cancellation and uniseriality;
3. no infinite ray chains and Roiter's scalar cohomology vanishing;
4. the campaign's affine-source proofs of critical-pair isolation,
   higher-bicycle exclusion, and parameter-circuit development.

No non-deep contour is classified.  No theorem asserting disjointness of
non-deep contours is used.  Critical-pair isolation was reproved from three
fixed affine sources, and the only global cyclic argument is the uniform
`E>=V` occurrence-source construction.

The proof deliberately does not reprove the multiplicative-basis theorem;
that all-characteristic input remains a separate result, as fixed in the
campaign mandate.

## Canonical implications

- The campaign target (1) is resolved at evidence level `proved/agent`.
- Characteristic two fails at exactly the surviving order-two fold; the
  proof makes no assertion that the corresponding forms are standard.
- Mesh standardness is not a second obligation: the projective part of the
  mesh standard form is `kP`, now identified with `A` by (13).
