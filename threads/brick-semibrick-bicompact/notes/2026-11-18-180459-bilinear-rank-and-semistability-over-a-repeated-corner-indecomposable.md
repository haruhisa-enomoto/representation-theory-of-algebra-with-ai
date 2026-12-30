# Bilinear rank and semistability over a repeated corner indecomposable

Date: 2026-11-18T18:04:59+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional basic algebra over an algebraically
closed field. Delete one loopless vertex, fix an indecomposable
module V on the complementary corner, and suppose one copy of V
has a cogenerated brick lift. Write u and q for the positive
dimension and codimension of its subspace in the coinduction
quotient G of V. Assume the radical of End(V) has cube zero.

**Theorem.** If min(u,q)≤2, infinitely many bricks among the
cogenerated lifts of powers of V give an infinite semibrick of one
ordinary dimension vector. The same conclusion holds at arbitrary
min(u,q) if all stable factors of the coefficient representation
defined below have dimension at most two at either vertex. In a
brick-discrete algebra with unbounded powers, a stable coefficient
factor of dimension l≥3 must have generic bilinear rank between 2
and l−1. There is also a necessary and sufficient semistability
condition for a mixed bilinear matrix to be invertible at some
multiple of an imaginary Kronecker dimension vector.

## The square bilinear matrix

Suppose A has only finitely many bricks of each ordinary dimension
vector. Unbounded input requires powers Vⁿ with n unbounded. Put
m=min(u,q) and p=|q−u|. The bounds for p≤2 are already finite.
For p≥3 a brick on any n>1 forces, up to duality, the radical
layers of G to have dimensions m,p,m. With a splitting of the
layers, its defining subspace is the sum of the n copies of the
outer complement and the image of a column with middle blocks
Bⱼ:K→E, where K=kᵈ and E=kⁿ. The bottom blocks can be chosen freely.
A brick on that power requires

    d²+n²−pdn = 1.

Its middle tuple is a brick of the p-arrow Kronecker quiver. It also
gives an invertible matrix Φ(B,B) in the formula below.
[Radical layers, corner morphisms and bounds at p≤2](2026-11-18-173728-radical-layers-and-kronecker-blocks-over-a-repeated-corner-module.md#three-radical-layers).

Write D₀,D₁ for the dual of the outer complement and the bottom
layer, respectively, both of dimension m. The coefficients of the
radical action are Cᵢⱼ:D₀→D₁. For two middle tuples Aᵢ:K′→E′ and
Bⱼ:K→E the term governing the radical part of a morphism from
the B-lift to the A-lift is the operator

    Φ(A,B) = Σᵢⱼ Cᵢⱼ ⊗ Aᵢ ⊗ Bⱼ* :
        D₀ ⊗ K′ ⊗ E* → D₁ ⊗ E′ ⊗ K*.

Here the star means ordinary vector-space dual. If the two tuples
have the same sizes, the operator is square. When it is invertible
and the ordinary Kronecker Hom from B to A is zero, the full corner
Hom is zero. This follows by first using the middle-layer morphism
equations, then the bottom equation. Tuples with injective stacked
middle columns define lifts, for example with zero bottom blocks.
They give subspaces in the same Grassmannian at common sizes. Its
family of A-modules has one ordinary vector and lies in one
irreducible component, using local bases for the subspaces. A pair
with zero Hom therefore gives an infinite semibrick of some fixed
ordinary dimension vector.
[Mousavand–Paquette, common-component criterion following Corollary D](https://arxiv.org/abs/2407.20877v2).

In particular, put

    C(x,y) = Σᵢⱼ xᵢyⱼ Cᵢⱼ

with x and y independent p-tuples of indeterminates. If its
determinant is a nonzero polynomial, choose linearly independent
scalar tuples x,y with invertible C(x,y). Both conditions are
nonempty open since p≥2. At n=d=1 these tuples have injective
columns and zero Kronecker Hom, and Φ(x,y)=C(x,y). Hence in a
brick-discrete algebra C(x,y) must be singular over k(x,y).

## Rank one after scalar substitution

Consider any square coefficient block of size l≥2. If its polynomial
matrix C(x,y) has rank one over k(x,y), it factors as a(x,y)b(x,y)ᵀ
with polynomial vector factors. Indeed divide a nonzero column by the
greatest common divisor of its entries to obtain a primitive column a.
Every column is a rational multiple of a. A denominator in lowest
terms would divide all entries of a, so every multiplier is polynomial.
The factors can be taken bihomogeneous. Every nonzero entry of the
original matrix has bidegree (1,1). Each polynomial divisor of a
bihomogeneous polynomial is bihomogeneous, by additivity of lowest
and highest total degrees in each group of variables in a domain.
The nonzero entries of a have one bidegree, the nonzero entries of b
another, and their bidegrees add to (1,1).

If a or b is constant, a fixed proper image or a fixed nonzero
kernel prevents Φ from being invertible at any positive sizes.
Otherwise the two bidegrees are (1,0) and (0,1), in either order.
In the first order Cᵢⱼ=aᵢbⱼᵀ. At equal sizes, after permuting
tensor factors, Φ(A,B) is the tensor product of the maps

    Σᵢ aᵢ⊗Aᵢ : kᵈ → kˡ⊗kⁿ,
    Σⱼ bⱼᵀ⊗Bⱼ* : kˡ⊗(kⁿ)* → (kᵈ)*.

Invertibility requires both factors to be isomorphisms, hence d=ln.
In the second order Cᵢⱼ=aⱼbᵢᵀ. Grouping bᵢᵀ with Aᵢ and aⱼ with Bⱼ*
gives the necessary equality n=ld. In either case the equation
d²+n²−pdn=1 becomes

    min(d,n)² (l²+1−pl) = 1.

Consequently min(d,n)=1 and l=p=max(d,n). A zero polynomial block
gives the zero operator. This proves that a singular block of size
two cannot give an invertible transfer on a real root when p≥3.

## Passing to stable factors of the coefficient

Regard the p² matrices Cᵢⱼ as the arrows of a Kronecker
representation of dimension (m,m). Semistability for weight (1,−1)
means dim S≤dim Σ CᵢⱼS for every S⊆D₀. If this inequality failed,
the subspace S⊗K′⊗E* would have larger dimension than its image
could have under Φ(A,B) at equal positive sizes. Thus any one
invertible transfer implies semistability of the coefficient.
Filter it by stable subquotients of weight zero. Such a filtration
can also be obtained inductively by taking a proper nonzero
subrepresentation of weight zero whenever semistability is not
strict. Its subrepresentation and quotient are again semistable,
by inclusion and inverse image. Each factor has dimensions (l,l).
In bases adapted to the filtration the scalar matrix and all the
rectangular substitutions are block upper triangular. At equal
sizes the blocks are square, so invertibility passes to every
diagonal block.

The product of the scalar determinants of the factors is the
determinant of the original scalar matrix. If it vanishes
identically, at least one factor is singular identically. A
singular factor of size one has zero transfer. A singular factor
of size two necessarily has generic rank zero or one. More
generally any factor of generic rank one can occur with invertible
real-root transfer only at the single unordered pair of sizes
{1,p}, by the factorization above. Thus an unbounded sequence in
a brick-discrete algebra requires a singular stable factor with
2≤rank C(x,y)<l, which proves the asserted bound. For p≥3 and
m≤2 a brick-discrete algebra has no brick on a power n>1.

## Testing other dimension vectors

For a tuple B:kᵈ⇉kⁿ form a p-arrow Kronecker representation by
putting

    T(B)ᵢ = Σⱼ Cᵢⱼ* ⊗ Bⱼ : D₁*⊗kᵈ → D₀*⊗kⁿ.

For fixed positive d,n, an invertible Φ(A,B) exists at a common
multiple of (d,n) if and only if at some multiple there is a B
for which T(B) is semistable of weight (n,−d). For necessity put
Mᵢ=T(B)ᵢ*. At equal sizes invertibility implies

    d dim W ≤ n dim Σᵢ MᵢW

for all subspaces W of the dual of the sink of T(B), by restricting
Φ to kᵈ⊗W. This is equivalent by annihilators to the ordinary
semistability inequality on the source of T(B). Both coefficients
in the inequality scale by the same integer at a multiple.

Conversely suppose B at some multiple has this property, and call
its sizes d,n. Allow Aᵢ:kᵈ→kⁿ to vary freely. The square matrix
space Σ Aᵢ⊗Mᵢ has no shrunk subspace. Indeed for any subspace of
its domain, let W be the span of its contractions against (kᵈ)*.
The subspace has dimension at most d dim W, and the sum of its
images under all evaluations is kⁿ⊗Σ MᵢW. The tensor blowup
criterion gives an invertible evaluation after replacing the left
matrices Aᵢ by matrices of sizes hn by hd for some h. Repeating the
fixed B diagonally h times makes the resulting mixed transfer a
direct sum of h copies of that isomorphism, now on equal sizes.
[Ivanyos, Qiao and Subrahmanyam, tensor blowups and shrunk subspaces](https://arxiv.org/abs/1512.03531v6).

Suppose d²+n²−pdn≤0. At all multiples of this size, injective
stacked middle columns form a nonempty open because d≤pn. Pairs
with zero Kronecker Hom also form a nonempty open. For negative
quadratic form this follows from the incidence dimension bound for
general stable tuples and the positive-dimensional choice of their
orbits. For zero quadratic form one has p=2 and d=n, and distinct
scalar second arrows with first arrow the identity suffice.
[Incidence dimension bound and zero-Hom pairs](2026-11-18-180252-brick-families-over-powers-of-two-corner-modules-and-a-frobenius-pairing.md#a-pair-with-zero-hom-at-the-new-size).
These two opens intersect the invertible-transfer open when the
semistability test succeeds. The lifts then give a fixed-vector
infinite semibrick. In particular, a brick-discrete example with
unbounded powers would send its unbounded real-root bricks to
semistable tuples under T but send every tuple of imaginary
dimension vector to an unstable tuple.
