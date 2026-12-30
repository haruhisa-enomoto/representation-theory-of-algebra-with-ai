# Orthogonality with coefficients and a brick Brauer–Thrall test

Date: 2026-12-22T07:20:43+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be an arbitrary finite-dimensional algebra over a field
k, and κ=|k|^{ℵ₀}. Use R, the [rank completion of the dyadic
matrices](2026-12-21-235652-one-differential-for-all-real-weights.md),
and the category 𝒞 of A–R bimodules finite projective over R.
Write f=t^⊥ in finite modules for a torsion class t of mod A.

## Equivalent conditions

1. A is brick-infinite.
2. For some t there is a nonzero A-module Y with no nonzero
   finite-dimensional direct summand and

       Hom_A(t,Y)=0,     Hom_A(Y,f)=0 or Ext¹_A(f,Y)=0.        (1)

   The left-hand test is required in either case.
3. In 2 one can take Y pure-injective and equip it with κ
   right R-actions commuting with the given A-action, with
   the following properties.
   Each makes it an object of 𝒞. The objects are pairwise
   orthogonal modulo the categorical radical, and for each
   one every nonzero summand in 𝒞 can be split in any ratio
   of R-dimensions. On the same finite projective coordinates
   the A-actions are approximately conjugate in rank, after
   allowing ambient free coordinates for the idempotents.

For E-finite A the second option in (1) works at both endpoints
of every maximal interval avoiding functorially finite points,
and hence throughout each such interval. For E-infinite A
the first option works with **zero actual bimodule Hom** in
both directions between distinct copies. In the latter
case Y is an ordinary direct sum of κ copies of one generic
brick. In neither case do we assert ordinary Hom-orthogonality
of these coefficient copies. They give different coefficient
structures on the **same** module.

## Finite and E-finite cases

For a brick-finite algebra every t is functorially finite,
so f has a finite cogenerator. If Hom(t,Y)=0 then every
finite submodule of Y is in f. Every nonzero such Y has
a nonzero map to the cogenerator. Indeed choose a nonzero
vector, separate it on each larger finite submodule and
take an ultraproduct of these maps along the directed set
containing every tail. The ultrapower of the finite
cogenerator is a direct sum of copies of it, by choosing
a basis of the ultrapower of k over k. For the other option
in (1) apply [Claim 231](2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md). This proves
2⇒1. For E-finite brick-infinite A apply
[Claims 230–235](2026-12-22-071406-which-ordinary-pure-injectives-occur-in-every-rank-realization.md) and
[the independent embeddings](2026-12-22-071945-many-independent-embeddings-of-a-single-completed-matrix-algebra.md).
There is a maximal interval as stated. Its realizations
are nonzero, satisfy the two required tests and have no
nonzero finite summand, since a finite member would give
a nonzero integral size. This proves 3 in this case.

## The rational function field inside R

Number bits starting with the least significant one. Let z_m
be the permutation matrix adding one cyclically to m bits.
The amplifications z_m⊗1₂ and z_{m+1} agree except on inputs
with all first m bits equal to one, so their normalized rank
distance is at most 2^{−m}. The limit z in R induces a unital
embedding k(x)→R by x↦z. For any nonzero polynomial p, the
nullity of p(z_m) is at most deg p, by the cyclic vector.
Thus p(z) has full rank, so is invertible. Also

    z^{2^m} = 1 on the first m bits tensored with the
              same adding machine on the remaining bits.

On its first bit the adding machine has the two-by-two block
matrix with lower-left entry 1, upper-right entry the next
adding machine, and zeros on the diagonal. Its commutator
with 1+E_{12} on that first bit is invertible, over every k.

Use the κ embeddings of the independent embeddings theorem.
Write z_i=ι_i(z). For each distinct pair i,j there is c>0
such that for all sufficiently large m,

    rk(z_i^{2^m} − z_j^{2^m}) ≥ c.                             (2)

For almost disjoint sets, the commutator test on the first
bit of the j-tail uses a unit commuting with the i-tail, so
the bound holds with c=1/2. In the construction by triples
the test unit on that j-position is a product of at most C
units, each commuting with one of the two tail operators.
Thus if the rank difference is δ each of the letters has
commutator rank at most 2δ with the j-tail. The commutator
of the product has rank at most 2Cδ, proving (2). All these
powers can be taken to use only positions beyond any fixed
initial segment.

## A generic brick

In the E-infinite case take the generic brick G from the
[curve construction](2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md#spreading-the-ring-epimorphism).
It is finite-dimensional over a central subfield K=k(x)
of its endomorphism division ring. Indeed its one-variable
center is finitely generated, hence finite over the field
of any transcendence basis. For each i take

    Y_i = G ⊗_K R,                x ↦ z_i.

These are finite free over R. Each is a direct sum of κ
copies of G over A. Here dim_K R=κ. For completeness, the
diagonal elements formed from arbitrary k-coefficients on
countably many disjoint nonzero diagonal dyadic projections
show that dimₖ R≥κ, using the sequence dimension argument
of [Claim 234](2026-12-22-071239-injectives-representing-exact-functors-into-finite-projectives-in-rank.md#independent-maps). The upper
bound follows by metric completion. To obtain the same
lower bound over K when k is uncountable, use the whole completed matrix algebra on the unused positions.
It contains a k-independent family of size κ. This family
is K-independent too. After clearing denominators it suffices
to know that

    Σ_{l=0}^d z_i^l a_l = 0

with the a_l on unused positions implies each a_l=0.
In the coordinates of the copy take enough initial designated
bits to have 2^m>d. Compress on the input string of m zero
bits and on the output string for l. Only that term remains,
of rank 2^{−m} rk a_l. In the construction by triples apply
the inverse of the coordinate-changing automorphism before
this argument. This proves the assertion.

Put t={}^⊥G∩mod A. Each finite quotient H of G lies in t,
since any nonzero map H→G would give a nonzero finite-rank
endomorphism of G. Hence a map from G to a finite member of
f has zero image. This proves (1), also for the copies. No
finite summand of a sum of copies of G is possible by this
test, or by projecting a finite-rank endomorphism to each
pair of coordinates. Pure-injectivity follows from Claim 234.

Every ordinary A-map between two such sums commutes with
the central K-action by taking its entries between the
individual copies of G. Thus the matrix B of any bimodule
map satisfies

    B z_i^{2^m} = z_j^{2^m} B

for all m, with scalar matrices on each side. Take a finite
approximation B₀ within ε in rank on the first N positions.
Choose m large enough for (2) on a tail disjoint from those
positions. The rank of the difference for B₀ is both at most
2ε and at least c rk B₀ by the tensor product formula.
Letting ε go to zero proves B=0. The splitting and approximate
conjugacy conclusions again follow by the [Fitting theorem](2026-12-22-071607-fitting-decomposition-and-the-radical-for-modules-finite-in-rank.md)
and the independent embeddings. This proves 3, finishing
the equivalence.
