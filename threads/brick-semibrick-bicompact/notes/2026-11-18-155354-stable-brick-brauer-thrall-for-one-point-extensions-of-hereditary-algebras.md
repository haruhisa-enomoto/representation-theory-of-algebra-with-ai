# Stable brick Brauer–Thrall for one-point extensions of hereditary algebras

Date: 2026-11-18T15:53:54+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let k be algebraically closed. Stable brick Brauer–Thrall II holds
for every one-point extension or coextension of a finite-dimensional
hereditary k-algebra, with arbitrary finite-dimensional extension
module. In particular every brick-infinite algebra in this class
has infinitely many bricks of one ordinary dimension vector stable
at one integral weight. This also holds for any connected bound
quiver algebra with three levels, only consecutive-level arrows,
and a unique source or a unique sink, with arbitrary relations.

We use categorical order on projective maps. Let s be the new
vertex, with End(P_s)=k and Hom(P_b,P_s)=0 for every old projective
P_b. The old projectives span the projective category of the base
B. This is one of the two one-point conventions; passing to the
opposite algebra gives the other. Write J_s for the functor on old
projectives P↦Hom_A(P_s,P) and let its right-exact extension to
finite B-modules be denoted by the same symbol. For a two-term
complex W of old projectives, put

    V(W) = coker(J_s(W⁻¹) → J_s(W⁰)) = J_s(H⁰_B W).

The extension exists by tensoring with the bimodule representing
the additive functor on finitely generated projectives. Equivalently
one uses any projective presentation to compute the displayed
cokernel, and the comparison of presentations gives the induced
maps. In particular the action of a chain endomorphism of W on V(W)
factors through its ordinary endomorphism on H⁰_B W.

A more general sufficient hypothesis on B is brick-finiteness and
scalar action on V(W) of all endomorphisms of each indecomposable
two-term presilting W over B. This holds if every indecomposable
τ-rigid B-module is a brick. Indeed H⁰_B W is an indecomposable
τ-rigid module or zero by the two-term correspondence. The dual
hypothesis may be applied to the opposite algebra.

## The differential at the new source

At zero new-vertex coordinate the differential and its orbit problem
are exactly those over B: a minimal presilting complex has disjoint
projective supports in the two terms. If the new vertex is positive
there is no differential entering P_s and its copies split off.
Suppose the new vertex is negative with multiplicity t. Fix the old
projective terms. The differential is

    [ d  x ] : W⁻¹ ⊕ (P_s⊗kᵗ) → W⁰.

Projection onto d is equivariant for the ordinary old changes of bases
and is an open linear projection. In the negative term the only
off-diagonal changes involving the new vertex run from its copies
to W⁻¹. Thus, over fixed d, these change x by d c with independent
c:P_s⊗kᵗ→W⁻¹. After these translations the fibre is precisely

    Homₖ(kᵗ,V(W)),

with the group GL_t(k) at its source and the chain automorphisms of
W at its target. The remaining action is linear and preserves direct
sums. Null-homotopic maps act by zero on V, as is also immediate
from the cokernel. Chain automorphisms of a minimal complex give all
its homotopy automorphisms; a homotopy inverse gives inverses on the
projective tops and hence invertible term matrices.

An open orbit upstairs projects onto the open orbit downstairs. Above
an open old orbit, openness upstairs is equivalent to openness in
this matrix space: intersection with the fibre over d gives the orbit
of the stabilizer of d, and the pure translations fill the kernel
of the quotient. Equivalently the base orbit and translation dimensions
add equally to the relative orbit and ambient dimensions. Open
differential orbits classify two-term presiltings in the fixed orthant.

## Finite type under integral coverage

Suppose B is brick-finite and satisfies the scalar-action hypothesis.
If A covers every integral g-vector, fix any compatible list of
distinct indecomposable B-presiltings W₁,…,Wₙ. Their direct sums
with arbitrary multiplicities are open old differentials on a common
orthant. For a single Wₕ and t=1 the effective fibre group acts by
scalars on V(Wₕ). Hence dim V(Wₕ)≤1. Failure of this inequality
under the scalar-action hypothesis exhibits the specific missing
class [Wₕ]−[P_s].

Omit zero functor values, which split off. Order the remaining
labels by nonzero actions on their V-lines. Composition gives
transitivity. Distinct indecomposable labels cannot be related both
ways, since the composite belongs to the radical and acts nontrivially
on a line. The effective algebra on the lines is exactly the incidence
algebra of this order. Every allowed block lifts through its own Hom
space; arbitrary invertible diagonal multiplicity blocks lift, and
the resulting matrix is invertible by the Krull–Schmidt criterion.
The group GL_t(k) is independent.

This is the full matrix problem between a single source label and
the labels of the target poset. It is the prinjective problem of
the bipartite poset with every cross comparison present. The open
orbit at every integral multiplicity, including arbitrary t, gives
weak positivity of its quadratic form, since the common scalar
stabilizes each matrix. Finite type and the lifting of decompositions
now follow from the [bipartite poset criterion](2026-11-18-142219-stable-brick-brauer-thrall-with-one-dimensional-radical-square.md#finite-type-of-the-remaining-matrix-problem).
There are finitely many old compatible lists by brick-finiteness.
Hence A is brick-finite. In the other alternative a missing integral
vector gives the [common-vector, common-weight stable family](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md).

## Hereditary bases

If B has Dynkin quiver, its module category has finitely many
indecomposables and their endomorphism rings are k. The general
criterion therefore applies, independently of the extension module.

If the hereditary quiver is non-Dynkin, take a nonzero nonnegative
integral dimension vector δ with hereditary Euler value q_B(δ)≤0.
For example extend the null root of an affine subgraph by zero;
extra edges can only reduce the value. The class δ in the projective
basis is integral since an acyclic path algebra has unimodular
Cartan matrix. It is missing in the fan of B. Indeed a two-term
presilting object of this class would be M⊕P[1], with M a rigid
module, P projective, and Hom_B(P,M)=0. To see the decomposition,
the kernel of the differential is projective and the differential
splits into the minimal presentation of its cokernel and a shifted
projective, since the image is projective over a hereditary algebra.
The class equation gives dimvec M=δ+dimvec P. Every nonzero
indecomposable projective summand of P would then have nonzero Hom
into M at its own vertex. Thus P=0, and rigidity gives
q_B(δ)=dim End_B(M)≥1, a contradiction. Padding the missing vector
by zero at s gives a missing vector for A, by the old-term observation.

Duality gives the same stable assertion for one-point coextensions;
module duality carries stable bricks to stable bricks with the
opposite weight. Finally, deleting the unique source or sink of the
specified three-level quiver leaves only arrows between the other
two levels. This bound quiver has no composable pair and therefore
its algebra is hereditary. All relations of the extension can be
arbitrary, as asserted.
