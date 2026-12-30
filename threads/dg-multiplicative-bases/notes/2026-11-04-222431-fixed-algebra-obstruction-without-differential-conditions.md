# Fixed dg algebras need not have multiplicative bases

Date: 2026-11-04T22:24:31+09:00
Agent: /root (Codex)
Status: proved/agent; not independently audited or owner-checked.

## Conclusion

Even without any basis condition on the differential, a finite-dimensional
proper connective dg algebra with representation-finite extended windows
need not have a homogeneous unsigned multiplicative basis. The obstruction
occurs for a connected local algebra quasi-isomorphic to k, with a
differential-stable radical and chain degrees -2,-1,0. In characteristic
zero a scalar-twisted version has no homogeneous multiplicative basis even
when signed products are permitted.

These are assertions about the given dg algebra. They do not change the
owner's selected question into one about quasi-isomorphic replacements.
They show that an unrestricted positive answer to the selected question is
false, and identify a reason to seek additional hypotheses on presentations.

## 1. An elementary obstruction from odd products

Let k have characteristic different from two. If a graded-commutative
graded algebra has a homogeneous unsigned multiplicative basis, then the
product of any two odd elements is zero. Indeed, for odd basis elements b,c,

    bc=-cb.

If this product were nonzero, both bc and cb would be basis vectors. Two
distinct basis vectors cannot be negatives of one another, and equality
would imply 2bc=0. Thus every such product is zero; bilinearity proves the
assertion for arbitrary odd elements.

This does not use radical adaptation, primitive identities, or a
differential. A nonzero odd product in a graded-commutative algebra is
already an obstruction.

## 2. A finite local dg algebra with cohomology k

Start with the graded-commutative algebra

    k[x,y] ⊗ exterior(u,v),
    |x|=|y|=0,   |u|=|v|=-1,

and differential ∂u=x, ∂v=y, ∂x=∂y=0. Give all four generators an
additional word weight one. The differential preserves weight. Quotient
by every monomial of weight at least three, obtaining A₁. Its basis is

    degree 0:   1,x,y,x²,xy,y²,
    degree -1:  u,v,xu,xv,uy,yv,
    degree -2:  uv.

Thus dim A₁=13. Its nonzero differential values are

    ∂u=x,       ∂v=y,
    ∂(xu)=x²,   ∂(xv)=xy,   ∂(uy)=xy,   ∂(yv)=y²,
    ∂(uv)=xv-uy.

The map from degree -1 to degree zero has image span{x,y,x²,xy,y²}
and kernel k(xv-uy). The map from degree -2 is injective with exactly
that image. Consequently the augmentation A₁→k is a dg quasi-isomorphism.

The underlying algebra is local: the positive-weight ideal J satisfies
J³=0 and A₁/J=k. Hence it is connected, and it has no nontrivial
idempotent decomposition. Moreover ∂J⊆J. This is not a direct product
with a contractible unital algebra, and the identity is not a boundary.

Since uv≠0 and vu=-uv, Section 1 proves that A₁ has no homogeneous
unsigned multiplicative basis in characteristic different from two.
This holds without imposing any condition on the differential or any
adaptation to radical powers.

A dg quasi-isomorphism induces an equivalence of derived module categories;
restriction preserves the underlying complexes and therefore the standard
cohomological windows. Thus C_d(A₁)≃C_d(k), with exactly d indecomposables
k,k[1],...,k[d-1], for every d≥1. In particular, d=3 also makes the
displayed chain algebra itself concentrated in [1-d,0].

The monomial basis is signed multiplicative and radical-adapted. In
characteristic two its products are unsigned as well. The next construction
shows that allowing signs does not rescue the unrestricted fixed-algebra
assertion in characteristic zero.

## 3. A scalar twist which obstructs signed multiplicative bases

For q∈k× use generators x,y,u,v with the same degrees and differential,
and relations

    u²=v²=0,   xu=ux,   yv=vy,
    yx=qxy,    yu=quy,   vx=qxv,   vu=-q uv.

Again quotient by all words of weight three. Call this algebra A_q.
It has the same thirteen normal monomials and the same differential
table as in Section 2.

Here is a construction verifying associativity and the normal basis.
Let E=k[x]⊗exterior(u) and F=k[y]⊗exterior(v), each with its displayed
differential and weight grading. On E⊗F, for homogeneous elements define

    (a⊗b)(a'⊗b')
      =(-1)^(|b||a'|) q^(wt(b)wt(a')) aa'⊗bb'.

The scalar is multiplicative in the two degree/weight pairs, so this
product is associative. The tensor differential is a derivation because
the differentials preserve weight. Its ordered monomials are
x^i u^ε y^j v^δ, with ε,δ∈{0,1}. The weight-at-least-three ideal is
differential-stable, and its quotient has precisely the stated basis.
This also verifies that uv is nonzero and that no additional relation
was introduced by the displayed presentation.

The same differential calculation proves A_q≃k for every q≠0. All the
locality, radical-stability and finite-window assertions from Section 2
therefore hold for A_q.

**Proposition.** In characteristic zero, A₂ has no homogeneous basis B
whose products lie in {0}∪B∪(-B).

**Proof.** Put

    W=span{xu,xv,uy,yv} ⊆ A₂^(-1).

The subspace W annihilates A₂^(-1) on both sides, since all words of
weight three vanish. Multiplication therefore gives a bilinear form on
V=A₂^(-1)/W with values in A₂^(-2)=k uv. In the quotient basis u,v its
matrix is

    M = [[0,1],[-2,0]].

Any homogeneous basis of A₂ contains two degree-minus-one elements whose
classes form a basis of V. Its sole degree-minus-two basis vector is a
nonzero multiple of uv. If B were signed multiplicative, the four products
of those two selected basis elements would give a nonsingular 2×2 matrix N
with entries in {0,1,-1}. There are C∈GL₂(k) and s∈k× with

    N=s Cᵀ M C.

For nonsingular bilinear forms, tr(N^(-1)Nᵀ) is invariant under such
congruence and scalar rescaling. For M it is

    tr(M^(-1)Mᵀ)=-(2+1/2)=-5/2.

But every nonsingular matrix N=[[a,b],[c,d]] with entries 0,±1 has

    tr(N^(-1)Nᵀ)=(2ad-b²-c²)/(ad-bc),

an integer. Indeed its determinant is ±1 or ±2. For determinant ±1
the assertion is immediate. For determinant ±2, all four entries are
±1 and ad=-bc, giving trace 0 or 2. In characteristic zero an integer
cannot equal -5/2. This contradiction proves the assertion. ∎

This proof does not assume radical adaptation or that the chosen basis
contains the identity. Thus it refutes, a fortiori, both unsigned and
signed homogeneous normed-basis existence for this fixed algebra.

## 4. What this changes

Finite representation type of the extended window constrains the dg
quasi-isomorphism class. It does not constrain multiplication among all
chain-level elements of an arbitrary presentation: A_q varies that
multiplication while remaining quasi-isomorphic to k.

The fixed-algebra approach remains a meaningful investigation if its input
class is further restricted, or if basis properties weaker than signed
multiplicativity are considered. The present examples have linear
differentials on J/J², so they do not settle the variant with ∂J⊆J².
The earlier quadratic diamond example obstructed differential compatibility,
but its underlying graded algebra already has an unsigned path basis.
Consequently neither example settles ordinary multiplicative-basis existence
under that additional differential-minimality condition. No positive theorem
for that condition is asserted here.

No computation or data output was used. These are explicit symbolic
constructions and proofs; no smallest-dimension or novelty claim is made.
