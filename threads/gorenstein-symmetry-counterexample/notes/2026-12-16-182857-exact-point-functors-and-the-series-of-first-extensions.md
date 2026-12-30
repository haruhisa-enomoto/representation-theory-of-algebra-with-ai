# Exact point functors on the coherent heart and the series of first extensions

Date: 2026-12-16T18:28:57+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Take the [coherent heart](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md) of any exact fully faithful
F with positive multiplicities T on a split basic finite-dimensional
directed algebra A. Assume at least two vertices. Let t be a sink,
P=Ae_t=S_t, 𝓗 the union, Φ the twist and π_n=Φ^{−n}π₀.

Each of the following choices gives a simple object S in Pro 𝓗
and an exact faithful point functor ω_S=Hom(S,−) on 𝓗. Choose a
block size r≥1 and a sequence of lines

    k a_i ⊂ (F^r P)_t,                      i≥0.

The corresponding S is the decreasing system

    π₀ P ← π_r P ← π_{2r} P ← ⋯,                                       (1)

with maps induced by a_i:P→F^r P. For fixed r these simple
objects are isomorphic exactly for eventual equality of the
lines. Their functors have only scalar natural endomorphisms
and no natural transformations between distinct ones except
zero. There are at least continuum many. For every nonzero
coherent U, ω_S(U) has countably infinite dimension and

    Ext^j_{Pro 𝓗}(S,U)=0                  for j>0.                     (2)

Thus the absence of any simple objects in the coherent heart
is compatible with each nonzero coherent object containing, in
its pro-category, arbitrary finite sums of any of these points.

Here is the extension calculation **between** points with
constant sequences a and b. Choose the same vector when the
lines coincide, and use T^r as block graph. Its edges denote a
basis of copies in each block of F^r. Take a,b as loop letters
at t by choosing that part of the basis. Use the free alphabet
of **first returns to t**, including these one-letter loops.
Let L_{ab} be the space on words in this alphabet neither
beginning in a nor ending in b. Include the empty word exactly
when a and b differ. Then

    Ext¹_{Pro 𝓗}(S_a,S_b) ≃ L_{ab}[[x]] / L_{ab}[x],                   (3)
    Ext^j_{Pro 𝓗}(S_a,S_b) = 0                for j≥2.

The first space has dimension |k|^{ℵ₀}. The action on (3) by
Φ^r with the specified returns is multiplication by x⁻¹ on the
quotient. The invariant subspace is L_{ab}, embedded by
u↦u/(1−x). **Every invariant extension** comes from the
finite-data category of [the periodic subobjects](2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md)
for period r. In that category, writing tildes for objects with
the specified returns, the forgetful map gives an exact sequence

    0 → δ_{ab} k → Ext¹(S̃_a,S̃_b) → L_{ab} → 0,                        (4)

and the higher extensions vanish. Thus forgetting the return
replaces countable word data by series modulo polynomials, and
also forgets the single scalar change of a return in the self case.

## 1. The functors

Each map in (1) is monic, and the minimal terms of the tower
in [§2 of the pro-object description](2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md#2-describing-a-subobject-in-pro-𝓗)
are P in block coordinates. Indeed the adjoint map onto P
is nonzero and P simple. Every subobject has eventually the
zero or full subspaces there, proving simplicity. A morphism of
towers on a tail consists of scalars c_i with

    b_i c_{i+1} = c_i a_i.

It is zero or an isomorphism, with the latter possible precisely
for eventual equality of the lines, and endomorphisms are scalars.
Natural transformations between the indicated functors are the
reversed pro-maps by Yoneda and the pro Hom formula.

Explicitly for a target at stage zero,

    ω_S(π₀ U) = colim_i (F^{ir} U)_t.

The transition takes a vector to its copy along a_i in the
outermost block. This is injective, and dimensions grow like
λ^{ir} for λ the Perron value, for all U≠0. The corresponding
formula at stage jr uses i≥j and F^{(i−j)r}. The functor is
exact by this formula, and faithful by applying it to the
image of a nonzero map. Formula (2) follows by [finite descent
in the pro-category](2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md#3-extensions-from-the-inverse-system):
in the double colimit one may compute with source P at each
tower stage. Indeed a class from an additional s block advances
can be pulled back to P by the next s transitions of (1) at
the same common stage. The result is zero by projectivity.
The same argument works after starting at any block stage.

There are at least two loops in the block graph at t for r=2,
so even a binary choice yields continuum many eventual classes.
Finitely many linearly independent maps from a given simple into
a coherent object embed the corresponding finite sum since the
endomorphisms are scalar. In particular this family describes
actual subobjects in the ambient abelian category.

## 2. Two ways of adding a loop

Use r as the unit of length hereafter. Put K_m=Hom_A(P,F^{mr}P).
This is the space on all based paths of length m from t to t in
the block graph. The product given by twisting and composing is
concatenation. This follows by applying F to maps on the direct
sum coordinates. Equivalently K_m=e_t C^{mr} e_t for C=F A,
and the initial P is the one-dimensional vertex projective.
Cutting at all visits to t gives the free first-return alphabet.
Compare the [source version of the free algebra](2026-12-16-153418-first-returns-and-the-quiver-on-its-own-moduli-spaces.md#1-the-algebra-of-returns)
which occurs in the extension bundles of stable objects.

Set U=Hom(S_a,π₀ P). It is the colimit of K_m by prepending a.
Identify Hom(S_a,π_{nr} P) with U by translation. The transition
from the tower of S_b acts on U by **appending b**, say B.
Indeed at relative length m the source step applies F^r to
the arrow previously represented and then precomposes by a.
The target step postcomposes by F^{mr} b. These are the two
multiplications on opposite sides of a path.

A basis for U consists of words with initial copies of a
removed. On that basis B appends b, except that the empty word
is fixed if a=b. Consequently as a k[x]-module with x=B,

    U ≃ (δ_{ab} k with x=1) ⊕ L_{ab}[x].                              (5)

The free generators are obtained by deleting trailing b's.
There are countably infinitely many because a first return may
spend any positive number of steps at a different vertex before
returning to t.

## 3. Taking the inverse limit

Use the product description of the homotopy limit in
[§1 of the pro-complex theorem](2026-12-16-182221-periodic-complexes-in-the-pro-category-and-a-geometric-lift-criterion.md#1-from-a-finite-complex-to-the-two-limits).
By (2), Hom and Ext¹ between the points are the kernel and
cokernel of

    ∏_{n≥0} U → ∏_{n≥0} U,             (v_n) ↦ (v_n−B v_{n+1}),

and all higher Ext vanish. On the scalar summand in (5) this
map is onto. On the free summand the cokernel map is

    (u_n) ↦ ∑_{n≥0} x^n u_n(x)          modulo L_{ab}[x].

Indeed the terms of a difference telescope, and any series
can be represented by constant coefficients. If the sum is a
polynomial v₀, put v_n=x^{−n}(v₀−∑_{j<n} x^j u_j(x)), again
a polynomial. This gives a preimage under the difference map.
This proves (3). Removing the first term acts by x⁻¹. The
invariant classes are represented by u/(1−x) since division
of any polynomial by 1−x leaves a constant remainder.
The dimension of (3) is |k|^{ℵ₀}. For the lower bound even
scalar sequences modulo finite support suffice. If the product
cardinality exceeds |k|, use the cardinality of a vector space
in terms of its basis, noting that the subspace of finite
sequences has smaller cardinality. In the equality case take
the independent geometric sequences with distinct nonzero
ratios, by Vandermonde on every tail. The upper bound follows
from the countable basis of L_{ab}.

## 4. Returning extensions

The category in (4) is the category of periodic pro-objects
embeddable into coherent objects, with return of period r.
It is exact in the ambient pro-category by (1) of [the finite
data theorem](2026-12-16-181819-periodic-subobjects-of-coherent-objects-and-the-predecessor-algebra.md). Every extension there gives an invariant
class. When the underlying extension splits, the extra datum
is an off-diagonal entry in the return matrix, modulo changes
of splitting. Thus the kernel is zero for distinct lines and k
when a=b, by §1.

To realize each invariant, take a word w of the basis of L_{ab}
and represent its element in U by u:P→F^{(j+1)r}P for some
j≥0. Prepend a if necessary to get positive length. Use the
following finite space and map to its F^r image:

    F^{jr} P ⊕ P,                     [ F^{jr} b     u ]
                                      [    0         a ].

The first tower is that of S_b with the indices shifted by j
blocks, canonically identified on the tail with S_b and its
return. In the difference calculation of §3, lifting the source
projections by the second summands gives their discrepancies
by the upper right entry at each consecutive step. On the tail
reindexed at n=j these give the same element w of U at every
step. Their class is therefore w/(1−x), up to the uniform
choice of sign in the difference. Taking sums proves (4).

Finally in the orbit algebra for F^r the module corresponding
to S̃_a has a projective resolution of length one. Indeed it
comes from the finite coefficient module P, and in the
[relative tensor resolution](2026-12-16-165136-a-nondegenerate-zeta-pairing-when-all-ordinary-euler-numbers-are-zero.md#2-the-two-length-categories)
both P and Q^{⊗r}⊗_A P are projective on the left. The latter
is a summand of the left projective dual of C^{⊗r}. After
induction the two terms are copies of the orbit projective at
t, with differential the difference between the identity and
right multiplication by a up to sign. Thus the ambient Ext²
vanishes against every target. The length category is Serre
there, so Ext² injects into ambient Ext² by lifting a splitting
of a two-extension via a one-extension, whose middle stays in
the category. Higher Yoneda extensions vanish by factoring
through a two-extension at the source. For the periodic-path
calculations and the related literature on Leavitt algebras
see [the circle modules](2026-12-16-132234-circle-local-systems-finite-presentation-and-the-periodic-count.md). Formula (3) concerns
extensions on the pro side, without any equivariance constraint.
