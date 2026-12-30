# Full subcategories of graded dg mesh categories

Date: 2026-12-16T12:15:03+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Statement

There is a category behind the entire Schur complement, including
the entries from unmatched rows to unmatched columns. Use any field
k. Take a [graded mesh matrix](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md) K with **integral arrow
multiplicities**, using c_x = 1. Its pairs will be denoted a → σa.
For each negative coefficient at (x,y) in degree d use an arrow
space V(x,y;d) of that dimension in absolute value. For a pair a → y
of degree n choose a mesh relation

    r_a ∈ ⨁_{x,d} V(a,x;d) ⊗ V(x,y;n−d)

whose tensor in each summand gives an isomorphism from the dual of
the first factor to the second. This is possible by the pairing rule.
Allow the empty relation. Paths in this note are written in traversal
order. Denote the graded path category modulo these relations by M(K),
with the choice of relations understood.

We will also keep the relations as part of a differential graded
category Γ(K). Use the free path category on the arrows above in
cohomological degree zero and one dashed arrow ρ_a from a to σa for
each pair, of cohomological degree −1 and internal degree n. The
differential is the derivation

    ∂(ordinary arrow) = 0,             ∂ρ_a = r_a.

It preserves internal degree. All generators have strictly positive
internal degree, and H⁰ Γ(K) = M(K).

**Corner theorem.** Suppose B is closed both ways and S is the
Schur complement on B. For a choice of mesh tensors for S there
is a quasi-isomorphism, identical on objects and preserving internal
degree,

    Γ(S) → Γ(K)|_B.                                                  (1)

In particular M(S) is isomorphic to the full graded subcategory
M(K)|_B. If D is the complement of B, the dg category on D obtained
by killing B has no negative cohomology. The matrix of Hilbert
series of its ordinary mesh category is exactly K_DD⁻¹.

The last assertion already holds when B is left closed or right
closed. In these statements a dg category is acyclic in negative
degrees if this holds on each morphism complex. An isomorphism or
quasi-isomorphism in (1) is not asserted to be canonical.

Thus, for the split ordinary AR data of a finite extriangulated
category, the entire recursion has a realization on graded categories.
On the lift the new category in (1) is literally the full subcategory
on the retained occurrences up to quasi-isomorphism. After this step
one can kill the indicated boundary by the dg ideal of its identities.
On the free mesh model this gives exactly the principal mesh, with
each relation retaining the terms through surviving vertices.
One uses this free model for the deletion.

We first prove the Hilbert series calculation. Then the two-endpoint
argument in the restriction theorem will identify a complex of
generators. Its single possible class in degree −1 has perfect
quadratic part. A final change of arrows removes all terms of length
three or more, even on the **folded** quiver.

## 2. When the inverse is nonnegative

Consider a finite upper unitriangular matrix A with the ungraded
pair rule of [the two-endpoint argument](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient),
and integral weights. Thus a pair identifies the entire earlier
row with the later column. Use arbitrary perfect mesh tensors as
above, and forget internal degrees. Let H be the matrix of dimensions
of the ordinary path category modulo the mesh relations. We claim

    A⁻¹ ≥ 0      ⇒      H = A⁻¹,      H^{<0} Γ(A) = 0.               (2)

Here nonnegativity is entrywise. Put P equal to the positions with
unmatched columns. First H A ≥ 1 by the last-arrow presentation,
where 1 denotes the identity matrix. Namely the kernel of the map
from paths ending with a specified last arrow to all radical paths
is generated, after summing over last arrows, by the mesh ending
there with arbitrary prefixes. Relations entirely inside the prefix
have already been imposed. Thus H ≥ A⁻¹. Each column of A⁻¹ has a
positive entry at P. Otherwise move its coefficients to the matched
predecessors. Applying Aᵗ to that vector gives the unit at the old
column endpoint, impossible by triangularity since the new vector
is supported strictly before the endpoint.

Consequently the functor F of paths from the sum of the vertices
in P, modulo relations, detects every vertex. We give the argument
for equality in (2) since a dimension inequality alone would not
suffice. Write h_x for the covariant representable at x in the
ordinary mesh category. The source and relation maps at u have form

    u → B(u) → σu,

where B(u) is the sum of the outgoing targets with multiplicities,
and σu is zero if absent. Use a basis of outgoing arrows for the
first map and the dual incoming basis for the second. Application
of F gives a zero composite with second map onto by last-arrow
factorization. These assertions include an unmatched row. By the
first-arrow presentation we have an exact sequence

    h_{σu} → h_{B(u)} → rad h_u → 0.

Start the presentation of rad^j h_x at j = 0 with U₀ = x and Z₀ = 0.
Inductively use

    h_{Z_j} → h_{U_j} → rad^j h_x → 0,

where U_j → Z_j is an arrow matrix surjective on F. Factor it
through the source at U_j by a scalar matrix B(U_j) → Z_j on
multiplicity spaces. This matrix is split onto since F detects
every vertex. Write B(U_j) = Z_j ⊕ U_{j+1} using this projection.
Taking radicals in the presentation means taking the image of
rad h_{U_j}. Since the relations already lie there, cancel the
summand h_{Z_j} in the first-arrow presentation. This gives the
next presentation with

    Z_{j+1} = σU_j,       U_{j+1} → Z_{j+1}

the remaining component of the second map at U_j. This component
is surjective on F. Indeed F(U_j) maps onto F(Z_j) by hypothesis,
so the zero composite puts the image from F(Z_j) in that from
F(U_{j+1}), and together they surject. This proves the induction.

The top at step j has multiplicities U_j since the relations are
arrows. The recursion U_{j+1} = B(U_j) − σU_{j−1}, summed over j,
therefore gives H A = 1. All sums terminate by triangularity.

The same presentation argument proves a fact used below even without
assuming A⁻¹ ≥ 0. If F detects every vertex then H = A⁻¹.

For the dg assertion use induction on the interval from u to v. At
distinct endpoints decompose a path by its first generator. The
subcomplex starting with an ordinary arrow has summands

    V(u,z) ⊗ Γ(A)(z,v),

and the quotient is Γ(A)(σu,v)[1] when the successor is present,
zero otherwise. Here [1] lowers cohomological degrees by one. The
induction hypothesis on proper intervals shows that only degrees 0
and −1 of cohomology are possible. The Euler matrix is A⁻¹ just by
counting words, with dashed arrows counted negatively. Equality at
degree zero therefore implies vanishing at degree −1. The diagonal
case is immediate. The induction applies since inversion restricts
to intervals.

For K_DD in the theorem take all D-occurrences between any two fixed
heights. Its triangular occurrence matrix has inverse the corresponding
coefficients of K_DD⁻¹, by convolution. The pair rule holds after
principal restriction. Apply (2) on all these finite intervals. This
proves the assertion about killing B.

## 3. The generators of the full subcategory

A free generating space for Γ(K)|_B consists of the nonempty paths
between vertices of B with all interior vertices in D. It includes
paths using dashed arrows. Denote it by W. The differential on W
has a linear part, splitting a dashed arrow through D, and a part
of word length two in W, splitting through B. Its linear part ∂₁
squares to zero.

In the component from a to y of internal degree n > 0 take the
following finite ordered set of occurrences:

    a at 0,    D at times strictly between 0 and n,    y at n.

Call the resulting matrix A. The complex (W,∂₁) in this component
is exactly the path complex Γ(A)(a,y). Its inverse entry at the
corner is −[t^n] S_ay. All other inverse entries are nonnegative,
as they are entries of the three elimination matrices for B or
diagonal units.

If the corner is nonnegative, (2) applies. If negative it equals
−1 by [the two-endpoint lemma](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient).
In this case H(a,y) = 0. Indeed every earlier vertex is reached
from an unmatched column by (2) on a proper interval. A nonzero
path class from a to y would give the same at y since a is the
first vertex. The detection argument of §2 would then contradict
the negative corner. The first-generator decomposition used in (2)
still shows that only degrees 0 and −1 can occur. Euler characteristic
gives a single class in degree −1.

Thus H(W,∂₁) consists of exactly the ordinary and dashed generators
prescribed by S. A positive entry records one relation generator
even if that relation ultimately has zero differential.

Here is an explicit cancellation. In each internal degree choose
cycle representatives for the cohomology and pairs b,∂₁b completing
them to a basis. In the free category replace ∂₁b by ∂b. This is an
invertible change, triangular in internal degree since every extra
term has at least two factors of smaller degree. Now the pairs are
contractible. The representatives of degree zero are closed, and
those of degree −1 have differentials which are words of length at
least two in degree-zero generators. To remove a word containing a
contractible generator in degree zero, subtract from the representative
that word with one such ∂b replaced by b. All other factors in the
word are closed. We are left with the free dg category on the
cohomology generators with a decomposable differential, together
with the independent contractible pairs. Inclusion of the former is
a quasi-isomorphism. Indeed words involving the pairs decompose into
tensor products of blocks of the former category alternating with
contractible generator complexes. Each such summand is acyclic
over the field. These operations only involve finite sums in each
internal degree.

The quadratic part of the surviving differential is consequently
computed by splitting a ∂₁-cycle through one B-vertex and taking the
two degree-zero classes. Projection to those classes ignores ∂₁
boundaries. The changes just described can add longer words, which
will be handled in §5.

## 4. The tensor in the quadratic part is perfect

Fix a negative corner A⁻¹_ay as in §3. In this section σ refers
to the pairs of A unless otherwise indicated. Write

    P_s = M(A)(a,s),           Q_v = M(A)(v,y).

By (2) on proper intervals, zero at the corner, and the endpoint
identity of [the two-endpoint lemma](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient),

    P_s = 0 for an unmatched row,    Q_v = 0 for an unmatched column,
    dim P_s = dim Q_{σs}.                                           (3)

Take a cycle Z representing a nonzero class of degree −1. Each
term is of the form p ρ_s q. Taking the two ordinary path classes
in all terms with the indicated dashed arrow gives a tensor

    Z_s ∈ P_s ⊗ Q_{σs}.

We show that **all these tensors are perfect**.

For s = a the image of the class under the first-generator
projection of §2 is nonzero in Q_{σa}, since its kernel complex
has zero negative cohomology. This is precisely Z_a after removing
the trivial initial path. Both spaces have dimension one.

For the induction, let s → t be an arrow with P_s and P_t nonzero.
It rotates to arrows t → σs → σt. For a linear functional on the
arrow space from t to σs, differentiate the identity ∂Z = 0 at
that arrow. Explicitly, cut at each occurrence of such an arrow,
apply the functional to it, and reduce the two remaining paths
to classes in P_t and Q_{σs}. A cut outside the mesh just formed
has a whole mesh relation on one side and vanishes. In the mesh
there are just two ways to use this arrow, as last arrow from
the relation at s or first arrow from the relation at t. We get

    (append b ⊗ 1) Z_s + (1 ⊗ prepend b′) Z_t = 0                    (4)

where b : s → t and b′ : σs → σt are the arrows paired with the
functional by the two mesh tensors. In particular b ranges over
the whole arrow space.

If Z_s is perfect, (4) puts all images of P_s under appending
b in the image of the contraction Q_{σt}^* → P_t of Z_t. As s and
b vary these span P_t by last-arrow generation, for t ≠ a.
Induction in the total order and (3) prove perfection.

Now insert a position x in B at a time strictly between the two
endpoints. For the paths from a to x use the vertices a, the
intermediate D-positions and x. Write P(x) for the ordinary path
space there. Define Q(x) dually on the interval from x to y.
These are precisely the two surviving ordinary generator spaces
of §3. The maps

    ⨁_s P_s ⊗ V(s,x) → P(x),       ⨁_v V(x,v) ⊗ Q_v → Q(x)           (5)

are isomorphisms. The sums run over the possible last or first
arrows with endpoints in A on the other side. For the first map
the only possible kernel is generated by the relation ending at
x. But its predecessor, if present in A, has no successor there
and hence zero P by (3). The same proof works on the other side.
Terms outside the time interval do not contribute.

Under (5) the quadratic tensor at x is the sum of Z_s with the
original mesh tensor through x inserted between their factors.
Indeed this is exactly splitting ρ_s through x in §3. A contributing
s has a successor in A, and each contributing v a predecessor,
by (3). Thus these tensors pair the summands in (5) bijectively,
using v = σs. Each is perfect. This proves the mesh assertion for
the quadratic part, including in arbitrary characteristic.

## 5. Removing all higher words

We prove a separate rigidity observation for the graded matrix S.
Suppose the differential of each dashed generator is its perfect
quadratic mesh plus words of length ≥ 3, homogeneous in internal
degree. An internally graded change of ordinary generators, the
identity modulo words of length two, makes all these differentials
quadratic.

First note a restriction on paths in the height lift. Call a vertex
cyclic if it is on a cycle of the partial successor permutation of S.
The graph of translation chains of cyclic vertices is a forest.
In fact the strict inequality at 1 makes its symmetric Gram matrix
positive definite, by the averaging argument of
[the reflection comparison, §2](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#2-local-data-for-reflections).
The graph is finite there. Each edge has integral weight ≥ 1.
A cycle would give a nonpositive value on the vector of ones on
its vertices. Each arrow in the lift joins distinct chains, with
its rotation between consecutive occurrences of the first chain.

Consequently a path from a to its successor in the lift, all of
whose vertices are cyclic, has length exactly two if it exists.
The walk on chains must return through the first neighbor visited,
since the graph is a forest and there is no intermediate occurrence
of the starting chain. There is only one occurrence of this neighbor
in the intervening interval, by rotation. This proves the assertion.

Use increasing word length l ≥ 3. A length-l error monomial in
the relation from a to σa has the form

    a → x₁ → ⋯ → x_{l−1} → σa.

Here and for the rest of the proof the successor is that for S.
Use the first arrow and the perfect tensor at a to change the
dual arrow from x₁ to σa by a scalar multiple of the remainder
of the monomial, of length l−1. This is homogeneous because the
complementary degrees add to the degree of the pair. In bases,
take the chosen first arrow as a basis element and change only
its dual. The contribution in the second-arrow slot cancels the
given monomial. The only further contributions in length l
come from the first-arrow slot of that changed arrow, hence from
the relation at x₁ if present. They have the form

    x₁ → ⋯ → x_{l−1} → σa → σx₁.

Linearity covers arbitrary changes of bases and parallel arrows.
All effects on words of length ≥ 3 already in the differentials,
and all products of two corrections to quadratic terms, have
length > l. Thus this propagation argument is linear at length l.
It also applies if the two slots are in the very same relation.

The propagation terminates. Its sequence of vertices is forced
by the displayed rotation, independently of the arrow coordinates.
Infinite rotation would require every one of the first l vertices
to admit infinitely many successors. A partial permutation on a
finite set has this property only on cycles. This contradicts
the path restriction just proved. Hence each error can be removed
by a finite sum of corrections. There are finitely many errors at
each length, and no relation has length larger than the largest
pair degree. Each change is invertible by internal-degree triangularity.
This proves the observation and completes (1).

## 6. What is realized in the original category

Take a split finite extriangulated category C over k with the
hypotheses of [the categorical proof](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md), using the ordinary
grading. Choose for the mesh tensors of K the classes of the AR
composites in the tensor product of irreducible spaces. They are
perfect by almost splitness. There is a graded surjection

    M(K) → gr_rad C

identical on the objects and ordinary arrow spaces. Indeed the mesh
composites vanish and radical layers are generated by irreducibles.
For B closed both ways the resulting diagram is

    M(S) ──onto──→ (gr_rad C)|_B  =  gr_{J_C} B,

where the filtration on the right is the restricted ambient
filtration. On irreducible spaces of the middle category there
is always a further graded surjection to the associated graded
of Irr_B filtered by images of the ambient radical powers.
Indeed decompositions into products of two positive-degree maps
give elements of rad_B². On matched rows and columns the composite
on these spaces from M(S) is an isomorphism by
[the filtered arrow theorem](2026-12-16-113351-radical-filtrations-on-irreducibles-and-reflection-functors-on-defects.md#2-the-filtration-on-the-middle)
and the dimensions of S. The part from injectives to projectives
has no such assertion. It records the irreducibles of the
**universal** full mesh subcategory, and can even be infinite.

For example take C split exact with one indecomposable, whose
endomorphism ring is k[u]/(u²), namely its category of finite
projectives. Then M(K) has one loop without relations, and gr C
kills its square. With two vertices one
can see infinitely many new generators upon restriction. Explicitly
use the split exact category of projectives on the radical-square-zero
quiver with arrows x → z → x and a loop at z, choosing the
projective category with this orientation. Every set is closed
both ways. Retaining x gives one generator at each degree ≥ 2
in M(S), the paths through z with any number of loops. In C the
corner at x is just k. Thus the distinction is necessary.

## Canonical implications

The full-subcategory construction on graded dg mesh categories
realizes the entire Schur complement of claim 40 in the integral
case. In particular it identifies the formerly unidentified block
at the universal mesh level. The inverse for a one-sided closed
set computes the Hilbert series after killing it, with vanishing
negative cohomology there.
