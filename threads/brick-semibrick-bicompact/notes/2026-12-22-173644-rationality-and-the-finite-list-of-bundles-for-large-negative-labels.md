# Rationality and the finite list of bundles for large negative labels

Date: 2026-12-22T17:36:44+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [curve theorem](2026-12-22-172437-the-generic-brick-at-a-maximal-torsion-class-lives-over-a-curve.md) for a finite-dimensional
algebra A over k at a maximal non-functorially finite torsion
class t. We are in the generic case. Put Δ=End_A G for the
generic brick and Z for its center. A negative is a nonzero
finite module in f=t^⊥ with all proper quotients in t.

Recall three facts. All negatives embed in G. Each fixed
negative embeds in every sufficiently large negative.
For all sufficiently large negatives E⊂G, all maps E→G
are restrictions of left multiplications by Δ. In particular
two such submodules are isomorphic iff translates by Δ×.
If E⊆W⊂G and W/E∈t with W finite then W is again negative,
by the [subspace argument](2026-12-22-172437-the-generic-brick-at-a-maximal-torsion-class-lives-over-a-curve.md#one-family-of-subspaces).
Thus we may adjoin to E any finite number of negatives
successively meeting the previous sum nontrivially.

## The field over an algebraically closed base

**If k is algebraically closed then Δ=k(z) for one
transcendental z.** Indeed Z is a one-variable function
field, so [Tsen's theorem](https://stacks.math.columbia.edu/tag/03RF)
gives Δ=Z. Take a [smooth projective model](https://stacks.math.columbia.edu/tag/0BXX)
C of Z and a very ample divisor D. Realize S=H⁰(𝒪_C(D))
as a finite-dimensional subspace of Z. For each point p
take the hyperplane Sₚ of sections vanishing at p.
The local fractional ideal it generates is 𝒪_C(D−p).
This is the separation of points and tangent directions
for a projective embedding.

Choose 0≠x∈G and a sufficiently large negative E containing
Sx. For any nonzero a,b∈S the submodules aE and bE meet
on abx. Thus Sₚ E is negative for every p. They have bounded
dimension and therefore only finitely many types by the
[semibrick bound](2026-12-22-172329-semibricks-on-the-free-side-and-countable-simples-at-a-maximal-class.md#the-free-side).
For distinct p,q with isomorphic modules there is c∈Z× with

    c Sₚ E = S_q E.

Take the 𝒪_C-span on both sides. At a point of C the span
of E is a nonzero finite free lattice in its rational span.
Consequently c 𝒪_C(D−p)=𝒪_C(D−q), as can be checked on any
one free coordinate locally. Thus c has a single simple
pole and defines a degree-one map to the projective line,
by the [degree formula](https://stacks.math.columbia.edu/tag/0AYZ).
This proves the assertion in all characteristics.

## A finite list for any central parameter

Return to any k and choose any transcendental z∈Z. Write
K=k(z), b=dim_K G and C=ℙ¹_k with coordinate z. A lattice
will mean a vector bundle 𝒱 on C realized inside the constant
sheaf of rational sections G, spanning G over K. We keep
the A-action and require the lattice to be A-stable. Write
𝒱(m)=𝒱(m∞), where ∞ is the pole of z. Two lattices are
identified here if related by a twist and a multiplication
by a∈Δ×.

For every sufficiently large negative N⊂G take its lattice

    𝒱(N) = 𝒪_C N.

This has rank b. Indeed choose a fixed negative containing
a K-basis and also x,zx for some 0≠x∈G. Every sufficiently
large N contains a translate of this negative, so it spans
G and contains a pair y,zy with y≠0. There are **finitely
many** lattice classes of these N, at most nb where n is
the number of ordinary simple types. For each representative
𝒱ᵢ the modules

    Pᵢ(m)=H⁰(C,𝒱ᵢ(m))

are negative for all sufficiently large m, are generated
as sheaves by their sections, and have k-dimension bm+cᵢ.
Here and below the phrase about generation means that the
sections of the indicated bundle generate it over 𝒪_C.

Indeed the spaces N+zN+…+zʲN are negative for j≥0 by
the overlaps. For all large j these are the full spaces
of sections of 𝒱(N)(j). Take the kernel of the generating
map 𝒪_C⊗ₖN→𝒱(N), twist by j, and use
[vanishing of the first cohomology](https://stacks.math.columbia.edu/tag/01XO).
The dimension formula follows by adding one point at a
time. A map between any two sufficiently late modules is
the restriction of a multiplier, hence carries their
generated lattices into one another. An isomorphism forces
the lattices to be equivalent. For any finite list of
inequivalent lattices, choose one late section module per
lattice with dimensions in one common interval of b consecutive
integers. At most n are possible per dimension. This gives
the claimed finite list.

For every sufficiently large N its lattice can therefore
be normalized to 𝒱ᵢ(m), with m tending to infinity as the
dimension of N increases. Indeed sections of the finite
list are bounded in any range with m bounded above.
We have N⊆Pᵢ(m) after this normalization. For each i fix
a late Pᵢ(lᵢ) in advance. For all sufficiently large N
with this i we can arrange a chain

    L = a Pᵢ(lᵢ) ⊆ N ⊆ Pᵢ(m) = P                     (1)

for some a∈Δ× by the uniform embedding property. The first
map into P is induced by an injection of vector bundles
of equal rank, since the map is scalar over K in the sense
of commuting with K and is invertible at the generic point.
Its cokernel is a finite length sheaf 𝒯. Its sections give
P/L by taking lᵢ large enough for H¹ to vanish.

## Over an algebraically closed field the inclusions are saturated

Take z with Δ=K as above. **N=P in (1)**. To see this let
R be the finite commutative algebra of scalars on 𝒯, namely
the sections of the structure sheaf of its annihilator
subscheme. Write T=P/L and W=N/L⊆T. Then

    W∈t,             RW=T.

The first assertion follows from negativity of N and
the second from generation of the lattice 𝒱ᵢ(m) by N.
For every unit u of R lift uW to an intermediate submodule
Nᵤ of P containing L. This is negative since uW∈t, and
generates the same lattice since RuW=T. Moreover it has
the same composition class as N. The [semibrick bound](2026-12-22-172329-semibricks-on-the-free-side-and-countable-simples-at-a-maximal-class.md#the-free-side)
forces it to be isomorphic to N. Indeed negative labels
of the same dimension are pairwise orthogonal unless
isomorphic, and the classes of a semibrick there are
linearly independent.

Thus Nᵤ=cN with c∈K× preserving the lattice, so c has
valuation zero everywhere and c∈k×. We conclude uW=W.
The units span R over the infinite field k, since adding
a suitable scalar makes any element a unit. Thus W=T as
claimed. The argument is vacuous for T=0.

Consequently over an algebraically closed field all but
finitely many negative types are exactly the disjoint
sequences Pᵢ(m) for m sufficiently large. Distinct m
are distinguished by dimension and distinct i by the
lattices. The full Hom formula is

    Hom_A(Pᵢ(m),Pⱼ(l)) =
    {a∈K : a𝒱ᵢ(m) ⊆ 𝒱ⱼ(l)}.                            (2)

In particular on a single sequence this is the space
of polynomials in z of degree ≤l−m (zero for l<m),
with composition given by multiplication. The vector
bundles and all Hom statements concern ordinary A-modules.
