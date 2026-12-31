# Maximal incoming tests and the obstruction to a finite fiber

Date: 2026-12-31T21:00:20+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over any field k, with left modules.
Fix t in tors(mod A), f=t^⊥ in finite modules, U=Gen t and
V={}^⊥f in all modules. Perpendiculars mean Hom vanishing.
Write C=t^⊥∩V in all modules.

**Result.** Assume C≠0 and fix s⊇t maximal with D=s^⊥∩V nonzero. Such s exist
by §1. Call N negative if it is a nonzero finite module in s^⊥
all of whose proper quotients are in s. There are always negatives
of unbounded dimension. Consider the condition

    for every negative E and F∈f, some embedding a:E→N into
    a negative N satisfies Hom(N,F) a=0.                       (K)

Under (K), either Fib(t) is uncountable or D contains a generic
brick. In particular **a two-element fiber is impossible under (K)**.
The condition holds automatically if s=t. If (K) fails, then for
some finite W∈s∩f and c>0, every sufficiently large negative N
satisfies

    dimₖ Hom(N,W) ≥ c dimₖ N.                                (B)

Thus a two-element fiber would require (B) at *every* maximal s.
Any other finite non-singleton fiber needs (B) or a generic brick in
the same core whose division ring is infinite-dimensional over every
commutative subfield containing k.

Under the sublinear condition (L) of §6 the fiber is uncountable
if k is algebraically closed, real closed or algebraic over a finite
field. In particular this applies if s=t. The argument in §6 gives
a necessary algebraicity property over arbitrary fields.

The new point is to maximize only the incoming half of the Hom tests,
keeping the outgoing tests of the original fiber throughout. We use
the pointed-union method of [maximal negative unions](../../brick-semibrick-bicompact/notes/2026-12-22-163709-infinite-bricks-as-maximal-directed-unions-of-finite-bricks.md)
and [their common extension test](../../brick-semibrick-bicompact/notes/2026-12-22-163800-the-common-extension-test-for-a-generic-brick-at-a-maximal-torsion-class.md).
The maximal class used here need not be maximal among all classes
failing functorial finiteness.

## 1. Maximizing one half

Assume C≠0. By first-order compactness there is a maximal s⊇t
in tors(mod A) for which

    D=s^⊥ ∩ V ≠ 0

in all modules. Indeed along a chain take the union. The outgoing
conditions for each finite F∈f are the first-order conditions
(DₖF)⊗_A−=0, and the incoming conditions also use finite
presentations. Include the sentence that the module is nonzero.

For every finite E∉s, each nonzero X∈D receives a nonzero map from E.
Otherwise s∨tors E would still work. Moreover there exist finite
P∈s and F∈f such that

    Hom(P⊕E,Z)=0=Hom(Z,F)   implies   Z=0                      (1)

even for arbitrary Z, by the same compactness. Take finite direct sums
of the finitely many tests. In particular formula (1) is stronger
than a test just on finite modules.

Every nonzero map from a negative N to any member of
s^⊥ is monic. In particular N is a brick. A negative exists by taking
a shortest nonzero s-free quotient of a nonzero finite submodule of
a member of D.

## 2. No maximal finite negative

Suppose N were a negative with no proper embedding into another
negative. Then for every embedding N⊆Z with Z∈s^⊥ one has Z/N∈s^⊥.
Otherwise lift a nonzero finite s-submodule of Z/N to its finite
preimage Y. A shortest nonzero s-free quotient of Y is a negative
receiving N nontrivially, hence monically. It must be isomorphic
via that map. This splits N off Y, giving a nonzero s-submodule of
Z, impossible.

Consequently every X∈D is transfinitely filtered by N. Every nonzero
such X receives an embedding of N by §1, and the quotient remains in
D by the preceding paragraph and quotient closure of V. At limits use
unions of the filtration and finite presentation of the incoming
tests on the remaining quotient. The process must stop by the set
of submodules. These filtered modules form a wide Grothendieck
subcategory with simple N, by the
[transfinite filtration criterion](../../brick-semibrick-bicompact/notes/2026-12-22-010304-transfinite-filtrations-by-possibly-infinite-bricks.md)
applied with torsion class s.

Every finite subset of such a filtered module is contained in a
finite N-filtered submodule. This follows by induction on the stages.
At a successor lift a finite generating set of N. The submodule of
these lifts has finite intersection with the preceding stage. Include
that intersection and the remainders of the prescribed elements
in a finite N-filtered submodule of the preceding stage, and add the
lifts. The limit case is by taking an earlier stage.

Fix 0≠X∈D. Since X^ℕ is also in D, the preceding property implies a
uniform finite bound on the number of N-factors needed to contain
**one element** of X. Otherwise put elements needing more than r
factors in the r-th coordinates of a single tuple. A finite N-filtered
submodule containing this tuple projects to finite N-filtered modules
of bounded length in X by wideness. This contradicts the choice.
Now X is a sum of submodules of this uniformly bounded length in the
wide category. Its Loewy length there is at most the same bound.
Indeed the images of the socle filtrations of these submodules give
a finite filtration of their sum with semisimple factors, since
quotients of coproducts of N are semisimple. Thus there is a nonzero
map X→N. This is impossible as N∈s^⊥∩mod A⊆f.

Every negative can therefore be enlarged properly. In particular
their dimensions are unbounded.

## 3. If the finite restrictions cannot be killed

Here is a uniform consequence of (1), useful independently of the
fiber question. Suppose finite B,F detect zero
in all modules, meaning that Hom(B,Z)=0=Hom(Z,F) implies Z=0.
For finite M, writing hom for dimension over k, there is a constant
c₀ independent of M with

    dimₖ M ≤ c₀ (hom(B,M)+hom(M,F)).                          (2)

For Z∈{}^⊥F in arbitrary modules, iterate the B-trace. Begin at Z₀=0
and take Z_{j+1}/Z_j to be the sum of all images of B in Z/Z_j.
The union exhausts Z because the remaining quotient is still in {}^⊥F
and receives no maps from B by finite presentation. A uniform finite
number of steps suffices. Otherwise choose for each j an element of
such a module outside step j, and form their tuple in the product.
This product is still in {}^⊥F by the finite tensor test. Functoriality
under projections contradicts exhaustion.

Write K(Z) for the intersection of the kernels of all maps Z→F.
It is a functorial submodule, commuting with products and filtered
colimits. Indeed it is the kernel of evaluation

    Z → Homₖ(DₖF, DₖF ⊗_A Z),

using tensor duality and finite presentation. Some fixed iterate Kᵐ
vanishes on B^⊥. For finite Z∈B^⊥ this is exactly the preceding trace
argument for its dual, using DₖF in place of B. The dual detecting
condition holds on arbitrary right modules by taking k-duals and the
two tensor tests. Every member of B^⊥ is a directed union of finite
submodules in that class, giving the assertion in general.

For arbitrary Z the quotient by ⋃ Z_j belongs to B^⊥. By functoriality
Kᵐ(Z)⊆⋃ Z_j. In fact Kᵐ(Z)⊆Z_n for one uniform n and every Z,
by the same product argument using commutation of Kᵐ with products.
For finite M the dimension of M_n is bounded by a fixed multiple
of hom(B,M), by induction using

    dimₖ M_{j+1}/M_j ≤ (dimₖ B) hom(B,M/M_j),
    hom(B,M/M_j) ≤ hom(B,M)+dimₖ Ext¹(B,M_j).

The final extension dimension is at most a fixed multiple of dimₖ M_j
by a finite projective presentation. Dually the codimension of Kᵐ(M)
is bounded by a fixed multiple of hom(M,F). This proves (2). In particular detection of zero
on all modules is equivalent to the existence of finite m,n with
Kᵐ(Z)⊆Z_n on all modules, since the converse is immediate.

Suppose (K) fails at E,F₀. For every negative N the restriction map

    Hom(E,N) → Homₖ(Hom(N,F₀),Hom(E,F₀))

is injective, by monicity of all nonzero maps on the left and the
failure of (K). Apply (2) with B=P⊕E and F from (1). Since N receives
no map from P, its dimension is bounded by a fixed multiple of
hom(N,F₀⊕F). Write W for the s-radical of F₀⊕F. It is in s∩f by
submodule closure of f. Once dimₖ N exceeds dimₖ(F₀⊕F), every map
from N into the s-free quotient of F₀⊕F vanishes by monicity.
This proves (B).

This argument distinguishes F∈f from F∈s^⊥. For the latter, any
embedding into a sufficiently large negative kills restrictions.
When s=t this proves (K) by §2, but in general the quotient into
the s-free part only reduces the obstruction to W.

## 4. Killing restrictions along incompatible embeddings

Assume (K). We may assume the fiber is countable. By
[geometric specialization](2026-12-31-184726-geometric-finite-tests-and-specialization-over-arbitrary-fields.md)
it then has no nonzero core object finite-dimensional over a commuting
field, and f is generated as a torsion-free class by a countable list
F₁,F₂,… . In fact finite geometric rank gives a power set on at least
countably many indices.

Call two embeddings a:E→N and b:E→M between negatives compatible if
they admit a common extension into a negative, with the composites
equal. If incompatible then for every Z∈s^⊥ the two subspaces

    Hom(N,Z) a,     Hom(M,Z) b

of Hom(E,Z) intersect trivially. Otherwise take two maps with common
nonzero restriction and take the sum of their images in Z. A shortest
nonzero s-free quotient of that finite sum is negative. Its composites
with the two maps cannot both vanish. If one is nonzero then that one
is monic on its domain and the agreement forces the other to be
nonzero as well. This gives the excluded common extension.

If every negative admits two incompatible embeddings, grow a binary
tree of them beginning at any negative E. After the two choices at
level n postcompose each with an embedding killing restrictions for
F₁⊕⋯⊕F_n by (K), and if needed with a proper enlargement by §2.
Incompatibility at the fork persists. Along each infinite branch α
the union X_α is countably dimensional and belongs to D. Indeed it
is s-free by finite presentation, and every map into any fixed F_j
vanishes on all sufficiently late stages by construction. The class
of finite targets receiving zero Hom from X_α is torsion-free, giving
the test on f.

Every nonzero map X_α→Y∈s^⊥ restricts nontrivially to E, since all
stage maps into Y are zero or monic. Choosing one such map for each
branch admitting it gives linearly independent restrictions to E.
For a finite list this follows by splitting the list at its first
fork and using the disjoint subspaces above. Restrictions from that
fork back to the root remain injective, by monicity on negatives.
Continue recursively on the two smaller lists.

Thus a fixed countably dimensional Y∈s^⊥ receives nonzero maps from
at most countably many branches. Each X_α gives a torsion class
Tors(t∪{X_α}) in the fiber. Two branches yielding the same class
must have a nonzero map from the first union to the second, since
the latter already receives zero Hom from t and is nonzero. Apply
the countability bound to one representative of each resulting class.
This contradicts countability of the fiber. In fact the tree gives
at least 2^ℵ₀ different classes.

## 5. A generic brick in the remaining case

Some negative E therefore has compatible extensions for every pair
of embeddings from it into negatives. Form the directed union G
over all such pointed embeddings up to isomorphism. A further map
over E is unique if it exists since its difference from another
would kill E and the source is negative. This construction is
set-sized. The union is infinite by §2 and is in D. Indeed every
stage has a further embedding killing restrictions for any given
F∈f by (K).

Every nonzero map G→Z∈s^⊥ is monic by restriction to stages. Every
embedding b:E→G extends to an automorphism of G. To see this, the
finite negative stages of G containing b(E) are cofinal among all
its stages. Regard them as pointed by b. Any pointed enlargement of
one of these stages by an embedding into a negative can be placed
back in G agreeing on that stage, simply by composing with the
original pointing E→G of the directed union on that stage. This
is the defining extension property of the full pointed poset.
As every other embedding out of E has a common extension with the
b-pointed stage, the stages pointed by b are cofinal in the same
poset. Thus taking their union gives the asserted automorphism.

Consequently Δ=End_A G is a division ring and Hom(E,G) has left
Δ-dimension one. For the first statement compare the restriction of
a nonzero endomorphism to E with an automorphism as just constructed.
Their difference must vanish since it kills E. Now take B=P⊕E and F
as in (1). Hom(B,G) has Δ-dimension one. Since Hom(G,F)=0, the
B-trace filtration of §3 exhausts G in finitely many steps.
All steps have finite Δ-dimension by the same estimate as in (2)
over Δ instead of k. The trace images are Δ-stable and evaluation
uses only dimₖ B coordinates. Finite projective presentations bound
the extension terms over Δ as well. Hence G is a generic brick in C.

The division ring cannot have finite dimension over any commutative
subfield containing k, by the finite-rank exclusion in §4. Finally,
a two-element fiber cannot have any brick in its core by the
[wide-core obstruction](2026-12-31-184503-wide-cores-and-the-obstruction-at-two-lifts.md).
This proves the assertions concerning (K).

## 6. A stronger obstruction over familiar fields

Consider the following sufficient condition for (K).

    For every W∈s∩f,     hom(N,W)=o(dimₖ N)                    (L)

as N ranges over negatives of dimension tending to infinity. The
estimate is uniform on that range, so (B) cannot hold. In particular
(L) holds if s=t. This last case is exactly the condition that every
nonzero object X of C has finite incoming annihilator t. Indeed then
the maximal choice is s=t, and conversely maximality at t gives the
annihilator assertion by §1.

**Theorem.** Under (L), if Fib(t) is countable, the generic brick of
§5 has endomorphism division ring Δ infinite-dimensional over k and
finitely generated as a k-algebra. All elements of every
finite-dimensional k-subspace of Δ are algebraic over k of uniformly
bounded degree on that subspace. If s=t, the same algebraicity and
boundedness hold on every finite-dimensional k-subspace of each
matrix ring M_r(Δ).

Consequently under (L) the fiber is uncountable over algebraically
closed fields, real closed fields and algebraic extensions of finite
fields.

To prove this let E₀ be the pointed stage used in §5. Whenever a
finite submodule H⊆G contains E₀ with H/E₀∈s, H is negative.
Indeed any nonzero map H→G extends to an automorphism of G by
restriction to E₀, since the restriction is nonzero and determines
the map. Thus all such maps are monic. A nonzero proper quotient
outside s would admit a nonzero map to G by §1. This proves the
assertion. Each finite stage containing E₀ satisfies H/E₀∈s by its
own negativity.

Fix r=1 under (L), or any positive r when s=t. Suppose some
finite-dimensional k-subspace of M_r(Δ) contains matrices of
unbounded degree, counting a transcendental matrix as having
infinite degree. Use a sequence T_j with 1,T_j,…,T_j^j linearly
independent over k. Fix a finite-dimensional k-subspace S⊆Δ
containing the entries of all T_j. Choose 0≠x∈G and a finite stage
E of G containing E₀, x and Sx. Inside G^r put

    M_{j,i}= E^r + T_j E^r + ⋯ + T_j^i E^r          (i≥0).

Here the powers on modules denote direct sums. Every coordinate
copy of T_j^i E, meaning the image of one coordinate E under T_j^i,
for i>0 meets the preceding sum on the image of x since T_j sends
that coordinate vector with entry x into E^r. The map on this
coordinate is either zero or injective, since a nonzero matrix
column has an invertible entry. Thus the contribution modulo the
preceding sum belongs to s, by negativity of E. It follows that
M_{j,i}/E^r∈s. For r=1 each M_{j,i} is negative by the preceding
paragraph.

For any fixed F∈f the numbers hom(M_{j,i},F) have sublinear growth
in i uniformly in j. For s=t restriction into Hom(E^r,F) is injective.
For r=1 take W to be the s-radical of F. Once dimₖ M_{j,i}>dimₖ F,
all maps into F land in W by negativity. Apply (L) and use
dimₖ M_{j,i}≤(i+1)dimₖ E. Modules below any fixed dimension
threshold contribute a bounded term.

Pass to a nonprincipal ultraproduct on j with field K, an extension
of k. The sequence T_j gives a matrix T over Δ⊗ₖK since all entries
lie in S. It acts on (G⊗ₖK)^r. Work in this latter module and put

    M_i= Σ_{a=0}^i T^a (E⊗ₖK)^r,     M=⋃ M_i.

This is a finitely generated K[z]-module with z acting by T and
commuting with A. For each fixed i all computations defining M_i
take place in the finite space (Σ_{a=0}^i S^a E)^r extended to K.
Ranks and dimensions are the ultraproduct values, by minors.
In particular the powers of T remain independent when restricted
to the r coordinate vectors with entry x, considered together,
by injectivity of evaluation Δ→G at x. Hence M has infinite
K-dimension. Also

    dim_K (DₖF ⊗_A M_i) = o(i)                 for each F∈f,

where the left side for fixed i is the ultraproduct value of
hom(M_{j,i},F), using a finite presentation of DₖF.

Localize M to K(z). This gives a nonzero module of finite rank
over the commuting field K(z), since a finitely generated torsion
K[z]-module would have finite K-dimension. Its underlying A-module
passes the incoming tests in s, first by inclusion of M into a
sum of copies of G over k, then by filtered colimits. For any F∈f
the K[z]-module DₖF ⊗_A M is torsion. Otherwise some vector coming
from a stage i₀ would have all its nonnegative z-powers independent
over K. Through power i−i₀ these come from DₖF ⊗_A M_i, contradicting
the sublinear bound. Thus the localization passes the outgoing
tests too. This is the excluded commuting-field object of C, proving
algebraicity and the bounds.

The division algebra Δ is infinite-dimensional over k since G is
infinite-dimensional over k and finite over Δ. It is generated as
a division algebra by the finitely many matrix entries of a k-basis
of A acting on a Δ-basis of G. Otherwise a nontrivial right-linear
projection of Δ onto the smaller division algebra of entries, acting
on row coordinates, would commute with A and contradict the brick
property, as in [the finite pp length argument](2026-12-31-183827-no-nonzero-torsion-core-has-finite-pp-length.md#a-finite-invariant-subspace).
By algebraicity the same entries generate Δ as an algebra, since
each nonzero element has inverse polynomial in that element.

Finally over an algebraically closed field algebraicity forces
Δ=k. Over a real closed field any nonscalar element gives a
subfield k(u) with u²=−1. Its centralizer equals k(u) by algebraicity
and algebraic closure of that field. Conjugation by u is an
involution whose negative eigenspace has dimension at most one
over k(u), since the ratio of two nonzero elements in it centralizes
u. This gives dimₖ Δ≤4.

If k is algebraic over a finite field, every element of Δ is
algebraic over the prime field. For any a∈Δ put L=𝔽_p(a). Right
multiplication by a on the left L-space Δ is diagonalizable with
eigenvalues in L by separability and normality. A nonzero eigenvector
b normalizes L. The field L and b generate a finite division ring,
since all words belong to the finite left L-span of bounded powers
of b and a finite domain is a division ring. It is commutative
by Wedderburn's little theorem. Thus b commutes with a, so a is
central by the eigenspace decomposition. This makes Δ commutative,
contrary to §5.

## Canonical implications

The general existence problem for a finite non-singleton fiber
remains open. Any two-element fiber must exhibit (B) at every
maximal s, and hence must have s strictly larger than t. Over the
three field classes in §6, any countable non-singleton fiber must
fail (L) at every maximal s. In particular if all nonzero core
objects have the same finite incoming annihilator t, the fiber of
a nonzero core is uncountable over these fields.
