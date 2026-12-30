# The minimum number of copies needed around finite parts of an infinite simple

Date: 2026-12-22T18:49:12+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a split finite-dimensional E-finite algebra over a
field k. Fix a maximal interval I=[u,s] avoiding functorially
finite torsion classes, W=s∩u^⊥ in finite modules. Write N
for the negative labels at s, the nonzero objects B of s^⊥
in finite modules with every proper quotient in s. Write
|X| for k-dimension. For a nonzero Y∈s^⊥ in all modules put

    w(Y) = sup_{S⊆Y finite} min_{B∈N} m_B(S,Y),

where m_B counts the least number of copies in a direct
sum of copies of B inside Y containing the submodule S,
with ∞ allowed. Use the [two coefficient spaces](2026-12-22-184544-preserving-the-number-of-copies-of-a-negative-label-around-a-finite-submodule.md)
and the [step preserving lower bounds](2026-12-22-184725-passing-to-a-new-negative-label-with-all-the-lower-bounds-intact.md).
An infinite almost torsion module at t is one whose shift
is simple in the large tilted heart at t.

## The range of w

For every d=1,2,…,∞ there is a family of |k|^ℵ₀ pairwise
Hom-orthogonal countably infinite-dimensional bricks G
with the following properties.

1. Each is almost torsion throughout I and has finite left
   Hom annihilator s. Each is Hom- and Ext¹-orthogonal to
   W on both sides.
2. Every finite part of G is contained in a direct sum of
   finitely many copies of a **single** B∈N, and w(G)=d.
   In the upper bounds one may always use simultaneous
   negatives which are orthogonal to W.
3. End G=k if k is infinite or if d=1 or ∞. For finite k
   and finite d one can take the degree d extension of k.
4. Any prescribed countable list of coherent tests vanishing
   on the [least definable category 𝓜_I](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md)
   may be required to vanish on the entire family. Thus for
   countable k one can put the family in 𝓜_I.

In particular w=1 means precisely a directed union of
negatives. When d>1 none of these G is a directed union of
**any monobrick**. Indeed every monobrick used for such
a union consists of negatives at its common left annihilator,
which would be s. Nevertheless the finite submodules up to
isomorphism are identical for all the G by Claim 245. When
k is algebraically closed even the endomorphism field
does not distinguish any of the values. The d=∞ family
has no uniform finite bound despite finite enclosure for
every finite part.

## Towers of powers

Add the Hom and Ext¹ tests on the W-simples to the countable
list, as allowed in [Claim 246](2026-12-22-080301-realizing-module-categories-with-countably-many-equations-at-one-infinite-label.md).
Use sequences

    V_i=U_i⊗k^{a_i} → U_{i+1}⊗k^{a_{i+1}}=V_{i+1},            (1)

where U_i are simultaneous negatives orthogonal to W, of
strictly increasing dimension. Require all matrix entries
to induce zero on the first i tests and the transition to
be monic. Also require for each 0≠x∈V_i that the image of x
have full support in the second factor k^{a_{i+1}}. Thus
no nonzero scalar row kills this image. Independent entries
give these conditions by joint evaluation for U_i.

Let G be the union. It lies in s^⊥ by finite presentation,
kills the specified tests and has annihilator s by the
fixed negative embedding test. Indeed any finite module
outside s maps nontrivially to a negative by taking first
its s-free quotient and then a shortest nonzero quotient
in s^⊥. Every fixed negative embeds into all sufficiently
large U_i. For any 0≠x∈G one has G/Ax∈Gen u. At every
sufficiently late stage this follows from full support by
the evaluation argument at u. Thus the same holds for all
proper quotients.

For clarity, G is almost torsion at every t∈I. In addition
to the preceding properties it suffices that an embedding
into a t-free module have t-free cokernel. Otherwise pull
back a nonzero finite Q∈t in the cokernel. If Q∈W use
Ext¹(Q,G)=0 and Hom(Q,−)=0 on t-free modules. Otherwise
θ[Q]>0 for the separator in the estimates, using the
nonzero u-radical. Every finite part of G is contained
in a finite L⊆G with θ[L]>−θ[Q]. Indeed first take a
copy of one U_i with this inequality by weight decay,
then enlarge with quotient in u, using that G/U_i is
a union of finite u-submodules. Choose L also containing
the intersection with G of a finite submodule mapping
onto Q in the pullback. Adding that finite submodule to
L gives an object of u^⊥ of positive θ, impossible.
This argument does not require a_i p(U_i) to tend to zero.

## Unbounded numbers and the scalar examples

Use the full step of the preceding note successively with
a_i→∞, increasing at every step. The step preserves for
each earlier stage S=V_l the lower bound

    m(S,P_s(V_i)) = a_l,                    i≥l,

initialized by (2) in the estimates. If S were contained
in fewer copies of some B inside G, all the copies would
be in a single later V_i, contradicting this equality.
This proves w(G)=∞. For infinite k and a fixed finite d
use the compression step with all a_i=d and only the
image of V₁ marked. Its lower bound d survives in G,
and (1) gives the upper bound.

Take the same U_i and multiplicities for all paths in
each construction. At each level use an alphabet of
cardinality |k| for infinite k, and two letters for finite
k in the unbounded construction. The simultaneous choice
in the step ensures that columns for different letters
have jointly independent entries even if the earlier marks
are different. The next U_i may be chosen independently
of these marks.

We check morphisms. A map from one union to another sends
V₁ into the target V_j for all large j. On V_j in the
source it must then be a matrix of scalars times 1_{U_j}
into the target V_j. Indeed take one initial copy of U₁
and expand its transition to V_j. Its coefficient maps
U₁→U_j are independent, by full support on any nonzero
vector. Composition

    Hom(U₁,U_j)⊗Hom(U_j,G_target) → Hom(U₁,G_target)

is injective by joint evaluation in the target. Since
the given map on that initial copy lands in the target
V_j, all coefficient maps U_j→G_target of the restriction
belong to the canonical multiplicity space of V_j.
Comparing at j and j+1 gives the intertwining equation
between the two transition matrices. For the same matrix,
independence of the entries forces the two scalar matrices
to be the same multiple of the identity, by comparing each
matrix unit. For jointly independent lists the two matrices
are zero. Thus End G=k and paths differing infinitely often
give zero Hom in both directions. Repeating each input
letter infinitely often gives the stated size of family.

## Division rings and the other finite values

There is also a short construction over any k whenever a
division k-algebra D of finite dimension d is available.
Use the space D in each multiplicity factor and transitions

    Σ_l b_{i,l}⊗L_{e_l}

where e_l is a basis of D including 1, L denotes left
multiplication and the b_{i,l}:U_i→U_{i+1} are independent
entries killing the first i tests. Arbitrarily many such
entries are available by the linear bound in the step.
Choose two disjoint lists with union independent, or for
infinite k the pencil given by their termwise linear
combinations with coefficient pairs (1,λ).

Every nonzero x has full support after one transition
since the e_l multiply each nonzero coefficient onto a
spanning set of D and the b_{i,l} are jointly monic.
The coefficient of 1 gives monicity. The preceding morphism
argument applies, with the intertwining equation on a
single path now forcing a common map commuting with left
multiplication. Thus End G=Dᵒᵖ. Different letters infinitely
often again give the semibrick. This works in particular
over finite fields with D the degree d extension.

Finally for any brick G∈s^⊥ and B∈N, the number w(G)
is at least dimₖ End G, with infinite dimensions read as ∞.
For a nonzero x∈G take arbitrarily many independent
endomorphisms and include their values on x in the finite
part. If this lies in the B-trace, so does x by invertibility.
Choose a nonzero coefficient in Hom(B,G) of x by slicing
against a linear functional on B in (1) of the estimates.
The corresponding coefficients of the values are linearly
independent since a nonzero endomorphism of G is invertible.
This proves the bound, giving equality for the construction
over D.
