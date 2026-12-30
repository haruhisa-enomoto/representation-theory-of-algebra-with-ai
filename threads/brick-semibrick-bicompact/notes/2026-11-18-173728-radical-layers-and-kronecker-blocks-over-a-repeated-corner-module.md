# Radical layers and Kronecker blocks over a repeated corner module

Date: 2026-11-18T17:37:28+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let i be a loopless vertex of a finite-dimensional basic algebra A
over an algebraically closed field k. Write B=eAe for the complementary
corner and F for coinduction modulo intermediate extension at i. Fix an
indecomposable B-module V, set G=F(V), H=End_B(V) and J=rad H. A
cogenerated lift X(Vⁿ,W) is specified by a subspace W⊆Gⁿ. Morphisms
are the corner maps carrying the first subspace into the second.
For fixed n and dim W the ordinary dimension vector is constant.
[Lift and dimension formula](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#submodules-over-the-corner).

Suppose **one copy** of V has a brick lift given by a subspace U of
positive dimension u and positive codimension q. If J³=0 and |q−u|≤2,
infinitely many pairwise nonisomorphic brick lifts on powers of this
V force an infinite semibrick of one ordinary vector. More precisely,
in a brick-discrete algebra a brick on Vⁿ requires n=1 if |q−u|≤1,
and n≤min(u,q) if |q−u|=2. H may be noncommutative. The argument
gives necessary radical layers and a matrix test when |q−u|≥3.
The statements also apply in one fixed successive radical layer
of the coinduction quotient at a vertex with loops.

## The invariant subspace determined by a brick on one copy

Assume A is brick-discrete. The brick locus in each nonempty
Grassmannian fibre is open, by the corner Hom equations. A brick
orbit has dimension dim End_B(Vⁿ)−1. Finitely many such orbits
cover the brick locus and have the same dimension. Each is
therefore open and there is exactly one if the locus is nonempty.
In particular H acts faithfully on G and

    dim J = u q.                                                     (1)

A full invariant flag of G exists since H is local with residue
field k. Choose an H-submodule S of dimension q. The chart of
u-planes complementary to S is open, dense and invariant. The
open brick orbit meets it, hence U is a complement of S. Using
G=U⊕S, the map

    J → Homₖ(U,S),       h ↦ pr_S h|U                              (2)

is injective since its kernel preserves U. It is bijective by (1).
In fact the group 1+Matₙ(J) acts simply transitively on the
complements of Sⁿ for every n≥1. At Uⁿ its stabilizer is trivial
by (2) entry by entry. Its orbit has the dimension of the affine
chart and is open. To see it fills the chart in every characteristic,
use the splitting and write a graph as β:Uⁿ→Sⁿ. The infinitesimal
action at β sends h to h₂₁+h₂₂β−βh₁₁. Its determinant is polynomial
in β. Under 1+Matₙ(J), β transforms by an affine map with linear
part β↦g₂₂βg₁₁⁻¹, of determinant one. Conjugation by g on Matₙ(J)
also has determinant one since g is unipotent. Equivariance of the
infinitesimal action makes its determinant invariant. It equals
its nonzero value at zero on the dense orbit, hence everywhere
on the chart. The graph stabilizer in 1+Matₙ(J) at each β is
trivial, since its equations on h=g−1 are the displayed linear
equations. Each orbit is open, so irreducibility gives transitivity.

For n=1 the chart is exactly the unique brick orbit. Two different
q-dimensional subspaces have different complement charts, as a
vector in the second outside the first extends to a complement of
the first. Thus S is the unique H-submodule of dimension q. Every
H-submodule is comparable with S by extending or restricting a
composition series. Moreover S=JᵃG for some a≥1. Take the first
a with JᵃG⊆S. If the inclusion were strict, its predecessor would
contain S properly. Choose a nonzero vector of U in Jᵃ⁻¹G, using
the decomposition by S. Its J-images belong to JᵃG⊆S and span S
by (2), a contradiction. Applying the argument to the dual
Hᵒᵖ-module gives S⊥=(rad Hᵒᵖ)ᵇ G* for some b≥1. Indeed the
annihilators of complementary subspaces are precisely the
complements of S⊥, and the morphism condition transposes.
Thus S also equals the b-th socle submodule of G.

## Normal form on a power

Let a brick be given on Vⁿ with n>1. Put v=dim W and d=v−nu.
The open orbit dimension in the Grassmannian gives

    1 = n²−(q−u)nd+d².                                             (3)

In particular d≠0, |q−u|≥2 and d has the sign of q−u. Indeed for
|q−u|≤1 the right side is at least 3n²/4. By taking annihilators
we may suppose q>u and d>0. The open orbit meets the dense chart
where projection W→Uⁿ is surjective. Transitivity on complements
of Sⁿ now gives a representative

    W = Uⁿ ⊕ L,        L ⊆ Sⁿ,        dim L = d.                    (4)

Choose coordinates E=kⁿ, K=kᵈ and an inclusion Z:K→S⊗E onto L.
For z∈S and ℓ∈U* let D(z,ℓ) denote the action on S of the unique
element of J corresponding to z⊗ℓ via (2). In a morphism to
another normalized object Z':K'→S⊗E', the semisimple entry is
a:E→E'. The image in S⊗E' of the radical part on U⊗E must lie
in im Z', so its off-diagonal block is Z'b with b:U⊗E→K'. By
(2) this specifies the radical entries uniquely. The remaining
condition is

    (1⊗a)Z + D(Z'b)Z = Z'c                                         (5)

for a unique c:K→K'. Here D acts on each matrix entry using the
linear extension of D(z,ℓ). The upper part of the action on U
imposes no condition because the target contains U⊗E'.

Even without a nilpotence bound, brickness implies dim JS≥u:
put a=0 and vary b on an endomorphism in (5). The resulting map
from Hom(U⊗E,K) to Hom(K,(JS)ⁿ/((JS)ⁿ∩L)) must be injective,
since its kernel gives radical endomorphisms preserving W.
Consequently un+dim((JS)ⁿ∩L)≤n dim JS. The dual bound applies
to the radical of (G/S)* when q<u.

## Three radical layers

Assume J³=0. In the positive case JS≠0 by the last inequality,
so the radical-power description of S forces S=JG. In particular
J acts trivially on U modulo S. Map (2) is now left H-linear
with H acting on the S factor, since h(U)⊆S for h∈J. Thus
J² corresponds to JS⊗U*. Write R=JS, P=S/R, r=dim R and p=dim P.
The operators D(z,ℓ) kill R, take values in R, and kill all of S
when z∈R. The last fact follows from J²S=0 and the identification
of J². The action on S is consequently given by a tensor

    C:P⊗U*⊗P → R,          C(z,ℓ,x)=D(z,ℓ)x.

Choose a splitting S=P⊕R. The top part Z_P of Z comprises p
matrices Zⱼ:K→E. Write Y:K→R⊗E for the remaining part. In (5)
the top equations are aZⱼ=Z'ⱼc, and the equation on R has the
additional linear term

    Φ(Z',Z)b = Σᵢⱼ Cᵢⱼ Z'ᵢ b Zⱼ.                                    (6)

In this formula b is a tuple of u maps E→K', and Cᵢⱼ:U*→R gives
the coefficients of that tuple in the output. If Z is a brick,
Φ(Z,Z) is injective. In addition the images of the Zⱼ span E
and their kernels intersect in zero. A nonzero b which vanishes
on all those images, or has its image in their common kernel,
would have Φ(Z,Z)b=0. Its map on U is nonzero since the full Z
is injective. Therefore

    n ≤ p d,        d ≤ p n,        r ≥ u.                          (7)

The integer r equals u. If r≥u+1 then q−u=p+r−u≥p+1. Equation
(3) gives n/d+d/n=q−u+1/(nd)>p+1, whereas (7) bounds the sum
by p+1/p≤p+1. Here p≥1 by nilpotence and S≠0. Thus (6) is a
square isomorphism for a brick, and p=q−u. Conversely, when r=u
and Φ(Z,Z) is invertible, the endomorphisms of (4) are in linear
bijection with the endomorphisms (a,c) of the p-arrow Kronecker
representation Z_P. Indeed each such pair has a unique correcting
b to satisfy the lower equation aY+Φ(Z,Z)b=Yc. For a brick its
Kronecker representation must therefore be a brick. In the
positive case the three radical-layer dimensions of G are

    dim(G/JG)=u,       dim(JG/J²G)=q−u,       dim J²G=u.           (8)

The negative case has the same statement for the dual coefficient
with u and q exchanged.

## The two-arrow case and the multiplicity bound

When q−u=2 we have p=2, r=u and |n−d|=1. Index the two arrows
by 0,1 and form the u by u matrix polynomial

    M(x,y) = C₀₀ + x C₁₀ + y C₀₁ + xy C₁₁.

If its determinant is nonzero as a polynomial, choose x≠y with
M(x,y) invertible. The two lifts (4) for n=d=1 with top columns
(1,y) and (1,x) and zero lower columns have zero Hom from the
first to the second. In fact the independent top vectors force
a=c=0, and (6) forces b=0. The two modules have the same vector
and belong to one irreducible component by varying their lines,
or by varying the subspaces over the entire Grassmannian. Thus A
has an infinite semibrick of one vector. [Mousavand–Paquette,
arXiv:2407.20877v2, equivalences after Corollary D, source lines
303–314](https://arxiv.org/abs/2407.20877v2).

In a brick-discrete algebra M is therefore singular over k(x,y).
It has a nonzero polynomial kernel column of degrees at most u−1
in each variable. To obtain it, use a nonzero minor of maximal
size h<u, select another column, and use the determinants of the
h-column replacements and the original minor. The equations on
the selected rows hold by expansion and all the other rows are
in their rational span. Rank zero allows a constant column.

For n=d+1 the Kronecker brick Z_P is the pair eⱼ↦eⱼ,
eⱼ↦eⱼ₊₁ for 0≤j<d. For d=n+1 it is the transposed pair. Indeed
an endomorphism of the first pair has successive columns of c
obtained by shifting the preceding column down, with zero
boundary entries. The last entry of each preceding column must
vanish. This leaves only scalar matrices c and then a=c₁₁ times
the identity. Transposition gives the other brick. Since
n²+d²−2nd=1, every brick orbit in the irreducible space of pairs
of matrices of this size is open, so these representatives account
for every possibility.

Extend the entries of b in (6) by zero to arrays on the integer
row and column lattice. For the first standard pair, each term
Zᵢ b Zⱼ reads the entry at (row−i,column+j) on the output
rectangle. On arrays this is multiplication by xⁱy⁻ʲ in the
Laurent polynomial representation. The transposed pair uses
x⁻ⁱyʲ instead. In each case the polynomial kernel column just
constructed, with the corresponding variable inverted, is a
nonzero finitely supported array killed by (6). Its support fits
inside the d by n input rectangle after an integer translation
whenever min(d,n)≥u. Thus a brick requires min(d,n)<u, and
|d−n|=1 gives n≤u. Dualizing gives n≤q when u−q=2.

Bounded n bounds all ordinary vectors over this fixed V, so
brick-discreteness excludes infinite input in the stated cases.
For the remaining cube-zero case with a one-copy brick and
unbounded powers, (8) and its dual require at least three middle
arrows and equal outer dimensions. By the separating-vector
result the outer dimension must also be at least two.
[Separating vectors and their duals](2026-11-18-171555-endomorphism-kernels-and-separating-vectors-at-a-deleted-vertex.md#actions-with-square-zero-radical).
The open residual condition is invertibility of the bilinear
matrix in (6) on unbounded real-root bricks of that larger
Kronecker quiver while the equal-vector Hom tests all fail.
