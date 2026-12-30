# Equidistribution for arbitrary finite translation quivers

Date: 2026-12-16T18:39:34+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The two different tests

Let K be a [graded mesh matrix](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#2-the-data-and-the-recursion)
**without** the strict inequalities. There are finitely many labels
V and a bijection τ : V ∖ P → V ∖ I. At a pair a = τy write d_y
for its positive degree. We have K(0) = 1 and

    K_{x,y}(z) = z^{d_y} K_{a,x}(z⁻¹).

The positive term at a,y records the pair, the negatives are the
arrows with positive integer degrees and the stated valuations.
Empty meshes are allowed. Arrows are locally finite in degree,
possibly infinite only from I to P. Take first integral arrow
multiplicities over a field. Use the graded path category M with
only the mesh relations, each pairing the two slots perfectly.
Allow finite sums of paths. The valued formulation is in §6.

For a set T of labels define Q(T), S(T) by the tests

    x ∈ Q(T)  ⇔  M(P,x) = [T](P,x),
    x ∈ S(T)  ⇔  M(x,I) = [T](x,I).                                    (1)

Here P and I denote also the sums of the boundary objects,
and brackets denote factorization. These are closure operations
by substitution. Equivalently Q-closed means that after deleting
T, every remaining vertex is reached by a **nonzero path modulo
the relations** from some original projective. S-closed is dual.
Write H for the least common hull.

**Theorem.** The [whole boundary recursion](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md) applies to (1).
In particular the two closed families are in canonical bijection
preserving size, hull, the boundary sizes at each step, and the
matching of omissions in the sense of §5 below. It works even when
a mesh has no Hom-finite realization. It uses no stopping convention
for an infinite path calculation.

There is a distinction from the positive case. For D = V ∖ T put

    G = K_DD⁻¹,       L = −K_TD G,       R = −G K_DT.

Then

    Q(T) = T  ⇔  G,L ≥ 0  and  G_{P,y} ≠ 0 for every y in D,          (2)

with zeros understood off D. Dually use G,R and the columns I.
The last condition can be essential. On a fully paired bidirected
triangle with τ the identity and unit arrow weights, G for T empty
is nonnegative. Indeed its power-series coefficients are polynomials
of the adjacency matrix, whose eigenvalues are 2,−1,−1. The values
at 2 are j+1, and at −1 they repeat 1,−1,0, giving nonnegative
entries. Yet there is no vertex in P. In the
[finite realization case](2026-12-16-181649-one-strict-inequality-per-mesh-characterizes-finite-hom-realization.md) the last condition follows
automatically, so the theorem recovers the same bijection as before.

For the exact definition of the earlier **TQ-OP conjecture** see
[op-invariance, §1](../../op-invariance/OPEN-PROBLEMS-EXACT.md#1-exact-background-definitions).
Section 7 proves that the above theorem solves it. In particular
the positive-part ladder is the right test for arbitrary finite
translation quivers, with a uniform finite bound for the first
hit if it ever occurs. See also the earlier
[mesh-category reduction](../../op-invariance/notes/2026-07-28-095020-orbit-surgery-transpose-symmetry-mesh-category.md)
by Claude, §§2–3. Its remaining maximal rank assertion follows
from Iyama's radical layers.

## 2. The one extra issue in restricting a mesh

The forward direction of (2) for G,L is the tagged ladder in
[§3 of the restriction proof](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#3-a-path-interpretation-of-the-sign-test).
It uses no inequalities on K at real parameters. Once G is
nonnegative, it is the dimension matrix of the ordinary mesh
after deleting T. Indeed in every finite height interval the
inverse entries are exactly the corresponding coefficients of G.
Apply [the finite triangular calculation](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md#2-when-the-inverse-is-nonnegative).
All paths and relations between these occurrences are inside
the interval. This gives the remaining assertion in (2) in
both directions. It also proves independence of the chosen tensors.

Take now a hull B and use D = V ∖ B, G,L,R as above with B in
place of T. Use a tilde to extend R by the identity in rows B
and L by the identity in columns B. The Schur complement

    C = K_BB − K_BD G K_DB                                             (3)

has the same mesh form, by the
[two-endpoint proof](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#5-rigidity-of-a-positive-coefficient).
That argument through its equation (5) uses only G,L,R ≥ 0 and
the matching rule. In particular the substituted column of any
pair in C is a combination of **paired** columns of K. With
P_B,I_B the uncovered columns and rows in C this proves

    R̃_{P,y} = 0   for y in B ∖ P_B,       L̃_{x,I} = 0   for x in B ∖ I_B.

What we need are the converses

    R̃_{P,b} ≠ 0   for b in P_B,           L̃_{a,I} ≠ 0   for a in I_B.    (4)

These were automatic using strict inequalities. An infinite
series with no boundary values now presents a genuine difficulty.

It suffices to prove (4) when B is a **maximal proper hull**.
Indeed for F ⊆ B and T = B ∖ F, take G′,L′,R′ for T in the
smaller matrix C. The [block formulas](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#6-why-the-recursion-is-reversible)
make positivity of G,L for T upstairs equivalent to positivity
of G′,L′ downstairs. On the new columns F, the old boundary rows
of the full inverse on D ∪ F are

    R̃_{P,F} G′.

Under (4), nonvanishing in each such column is equivalent to
nonvanishing from P_B in G′, since all factors are nonnegative.
The old columns in D still have their nonzero entries by the
same block formulas. Thus (2) gives precisely the restriction
of the Q-closed family to B. Dually we get the S-closed family.
This also identifies all the smaller hulls. Iterate along covers,
using associativity of Schur complements. Formula (4) propagates
by multiplying the two extended rectangular matrices at successive
stages, as is seen by solving the successive elimination equations.

## 3. The finite module at a cover

Assume B is maximal proper. Write M_D for the path category after
deleting B. Some nonzero homogeneous map runs from a projective p
to an injective i in D. Indeed every member of D reaches such
an i, and that i is reached from P. For every x in D,

    M_D(p,i) = [x]_{M_D}(p,i).                                        (5)

In fact B ∪ {x} has full hull, and factorization between the two
boundaries does not change under either closure, by (1).
Choosing a map of least possible degree over **all** such endpoint
pairs shows also that there is only one p and one i in D. A second
projective would give a strictly shorter nonzero suffix in a
factorization (5), and dually for an injective. Only (5) will
be needed in the argument.

Choose a nonzero functional on a homogeneous part of M_D(p,i)
of degree m. Pair paths by composition into that functional.
The image of the resulting natural map

    M_D(p,−) → dual of M_D(−,i),     with complementary degrees to m,

is a **finite** covariant module A. The source is generated at
p in degree zero. The target detects every nonzero element by
some further composition to i. Thus A has simple top p and
simple socle i in degree m. By (5) it is nonzero on every x
in D. Extend by zero, and write h(z) for the column of its
graded dimensions.

Here is a useful form of the [top and socle estimate](2026-12-16-181649-one-strict-inequality-per-mesh-characterizes-finite-hom-realization.md#2-a-bound-for-functors-with-simple-top-and-socle).
For any finite graded covariant module with dimensions h, write
t,s for its graded top and socle vectors. There are nonnegative
series E_y such that

    (hᵗ K)_y = t_y + z^{d_y} s_{τy} − E_y.                            (6)

Drop the socle term at y in P. At a pair take the complex of
the values at τy, the middle, and y. Shift contributions from
each incoming arrow by its degree, and from τy by d_y.
The first kernel is the socle at τy by the perfect pairing.
The last cokernel is the top at y. The remaining middle
homology gives E_y. At an unmatched end use the kernel of the
arrow map. All sums are locally finite, and E_y can be a series
at unmatched ends with infinitely many incoming arrows.
If the module is supported in degrees 0 through l,

    deg E_y < l + d_y                       for every paired y.        (7)

Indeed the middle degrees are strictly between the endpoint
shifts. For contravariant modules the transpose formula uses
K acting on a column, with socle at y contributing to row τy.
In particular the module A just constructed satisfies

    hᵗ K ≤ e_pᵗ,

since i is an original injective.

## 4. Why no new projective can be invisible

Let b in P_B have R̃_{P,b} = 0. Set

    v = R̃_{−,b}.

Thus v ≥ 0, it vanishes at P, and v|_B = e_b. Also

    (K v)_D = 0,            K v ≤ e_b,                                (8)

by (3) and the absence of a pairing at b. If v is polynomial
we reach a contradiction. Choose y maximizing deg v_y + d_y on its support.
The top term of z^{d_y} v_y in row τy cannot be cancelled,
by strict intermediacy of the arrow degrees. This contradicts
(8). So assume v has infinite support in degree.

The vector v is the graded dimension vector of a cyclic right
module V_b. Take the paths ending at b with all other vertices
in D, modulo the surviving relations, and include the identity
at b. Act by precomposition, killing terms which visit B before
the final endpoint. In each weight use the finite interval with
the D-positions before b and b last. Its inverse consists of
entries of G and R, with the diagonal at b. These are nonnegative.
The [finite triangular calculation](2026-12-16-121503-full-subcategories-of-graded-dg-mesh-categories.md#2-when-the-inverse-is-nonnegative)
identifies the dimensions with v. Equivalently one can use the
quotient of the representable by the paths visiting B early.

Using the module A of §3 gives

    0 = hᵗ K v,              hᵗ K ≤ e_pᵗ,             v_p = 0.

Hence hᵗ K vanishes identically on **each** label with v_y ≠ 0,
by coefficientwise signs.

**First observation.** Every such y has τy in D. Otherwise take
a finite graded quotient F of V_b with simple socle at y. To
construct it, truncate at a degree where the y component is
nonzero, choose a nonzero homogeneous element there and divide
by a maximal graded submodule avoiding it. Its span is simple.
Every nonzero graded submodule contains it, and the socle is
graded, proving the assertion. The top is still b, the only
value on B. Write l for the dimension column of F.

By the contravariant version of (6), (K l)_D ≤ 0, since neither
b nor τy lies in D. But hᵗ K l = 0 since l is supported on the
support of v. The module A sees every vertex of D. Thus
(K l)_D = 0. Together with l|_B = e_b this forces l = v by
inversion on D. This contradicts the finiteness of F.

**Second observation.** There can be no finite nonzero coordinate
v_y either. Suppose there is one and maximize

    deg v_y + d_y

among the polynomial nonzero coordinates. By the first observation
τy is in D. Choose any nonzero map of some degree l from an
original p′ to τy after deleting B. As in §3, using these endpoints
make a finite covariant module with simple top p′ and simple
socle τy in degree l. It need not see all of D. Its dimension
row times K v is zero by (8). Formula (6) gives

    z^{l+d_y} v_y = Σ_x E_x v_x.                                     (9)

All terms on the right are nonnegative. Hence every contributing
v_x is polynomial, and x is paired since v vanishes on P.
By (7) every term has degree strictly below the degree on the left.
This is impossible.

Finally v_b = 1 itself is finite and nonzero. This contradiction
proves (4) at b. The opposite argument proves it at the injective
end. This completes the restriction theorem in §2.

## 5. Equidistribution

Now run the [boundary recursion](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#2-the-data-and-the-recursion).
For clarity take a Q-closed T with hull B. Work inside B, which
we may do by §2. Then T contains I_B. Indeed all maps from
P_B to I_B factor through T by (1) and the hull test. Conversely
a set containing I_B has full hull by S-closure. Dually a
full-hull S-closed set must and need only contain P_B.

If these boundaries are empty both full-hull sets are B. Otherwise
delete I_B on the Q side. Exactly the surviving original columns
remain projective in that principal matrix, since I_B consists
of unmatched rows. Thus (1) on the remaining deletion sets is
unchanged. Dually delete P_B on the S side. Rotation twice
identifies the two principal matrices by translation with a
diagonal shift of degrees. This carries (2), including nonvanishing,
to the identical test. We have the same smaller problem on both
sides, with the same cardinality removed. This proves the recursive
bijection, natural under isomorphism and inverted on the opposite
mesh.

It matches omitted vertices by fixing each common outer omission
and following the recursively matched endpoint by the current
successor. The [product identity on finite order-convex sets](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#5-a-matching-with-a-product-identity-on-every-interval)
continues to hold. Indeed its proof uses the elimination formula
and the two-endpoint rigidity, and no finiteness of a parabolic.
Thus even with infinite parabolic there is a matching with that
identity. We make no assertion that periodic middle sorting is
defined in this generality.

The [strict difference of the two boundary blocks](2026-12-16-151337-universal-boundary-paths-separate-the-hulls.md#3-why-the-witness-can-be-chosen-between-the-old-boundaries)
holds too, by exactly the block calculation there using (4) and
(2). Every hull cover omits exactly one projective and one
injective of its larger hull by §3 inside that hull.

## 6. Valuations

Here are details for the normalized weights. Use the cyclically
equivariant biregular copies of
[the path test](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#3-a-path-interpretation-of-the-sign-test).
Retain whole fibres of labels. Rotation pairs the lifted arrows,
and simultaneous cyclic permutation of the copies is transitive
over each label. On normalized sums of copies the matrices and
their transposes compress to the given matrices. In particular
nonvanishing to a fibre means detection at every copy in it.

An empty pair of possibly unequal fibre sizes contributes no
arrows out of its start or into its end. Keep the original
boundary convention. A Q-closed set must contain the end and
an S-closed set the start. If a Q candidate fails this necessary
test the mixed positivity in (2) fails at that pair by its
isolated column. Otherwise the empty pair has no role in the
left test. The right test is dual. In the restriction at a hull
both endpoints lie in B. Leave that mark aside throughout the
copy calculation and restore it unchanged on the same empty
row and column at the end. In particular a label b left unmatched
in the smaller mesh cannot be such an end. The copy calculations
below use the prescribed P,I even at these isolated rows and
columns.

The tagged ladder on the copies gives necessity in (2) as before.
For sufficiency, if G ≥ 0 the last-arrow estimate on dimensions
H on the copies, compressed to normalized sums, gives H K_DD ≥ 1,
so H ≥ G. This gives reachability by the additional condition
of (2). When it holds, the ladder gives nonnegative G on the
copies before compression, so the actual dimension equality
follows there. Similarly the three rectangular and square
elimination matrices at a hull are nonnegative before
compression. For the rectangular ones simply use the ladder
with a single starting copy, as in the cited argument.

Apply two-endpoint rigidity to (3) on copies. The lifted
Schur complement acts on normalized sums as C. A matched end
on the copies has a unique positive term at its last degree,
and every copy of the end has the same last degree and matched
starting label by cyclic symmetry. Thus this positive term
survives compression. Unmatched ends downstairs are therefore
unmatched on all the copies, with the convention just made for
the empty marks.

For a maximal proper hull in the **label** problem, (5) holds
with x denoting its entire fibre. Choose a functional at one
pair of boundary copies in §3 and sum its image module over
the cyclic permutations. The resulting finite module is
positive at every copy of D. All its top and socle constituents
are still on the appropriate boundaries. These are the only
requirements on this module in §4. Run that proof for a single
copy of b, using single copies again in (9). Its column vanishes
at P if the compressed column does, by nonnegativity. The
positive copy term cannot disappear on compression. This proves
(4) and all the preceding conclusions for valuations.

## 7. The original clipped ladders, and a finite cutoff

Use now the original ordinary degree-two quiver, with all arrows
of degree one. Delete any set T and keep D. In the induced quiver,
erase pair marks for which an endpoint is gone or the middle is
now empty. This has **no effect on the ordinary path category**.
The projective hit test still uses the original set P.

Write A for the arrow matrix on D and U e_y = e_{τy} when the
mark remains, zero otherwise. For the split case the degree-j
path dimensions H_j satisfy

    H₀ = 1,      H₁ = A,      H_{j+1} = (A H_j − U H_{j−1})₊.          (10)

Indeed the completion in path length is a τ-category by
[the first- and last-arrow presentations](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md#2-degree-zero).
More explicitly the positive series are its radical. A last
arrow presentation of each radical has as kernel the image of
the one relation at its end split by last arrow, or zero.
The dual presentation works by the same perfect tensor.
Only the nonempty surviving pairs enter its translation.
[Iyama, τ-Categories I, §7.2](https://doi.org/10.1007/s10468-005-0968-5)
(text, lines 1400–1439)
gives the projective covers of the radical powers by exactly
this recurrence for j ≥ 1. No Artinian hypothesis is imposed in §7.2.
Taking tops gives the layers, the homogeneous parts of the
ordinary mesh. Thus the possible infinite dimension of the
completion does not affect (10).

For valuations one can start with the sum of the copies of the
target. Iyama's additivity applies to that sum. All vectors are
constant on fibres, so taking positive parts commutes with
compression to normalized sums, as do A and U. Applying it on the
opposite side gives the transposed layers in normalized
coordinates. In particular the
[Full-Rank Mesh Lemma of op-invariance](../../op-invariance/notes/2026-07-28-095020-orbit-surgery-transpose-symmetry-mesh-category.md#3-mesh-category-identification-verified-and-reversal-duality-proved)
holds in every degree. Indeed in the displayed path presentation
there the kernel dimension of the last map is the dimension
of its source minus the positive part of the raw difference.
This is the minimum of the two dimensions for the preceding
map, exactly maximal rank.

In the [TQ-OP definition](../../op-invariance/OPEN-PROBLEMS-EXACT.md#1-exact-background-definitions)
the extra guard on the subtraction is exactly the erasure of an
empty middle. Thus each column of (10) is precisely the given
unbounded run. A source is grounded if and only if some nonzero
path in M_D reaches it **from** P. So the deletable D are the
complements of Q-closed sets. In the reversed quiver they are
the complements of S-closed sets. Section 5 proves TQ-OP in
all sizes.

In fact every possible first hit in a nonempty D occurs by

    2(|D|−1).                                                         (11)

Take the subset A₀ of D reached from P, including the surviving
projectives themselves. Delete also D ∖ A₀. This does not change
the paths **from P** to the surviving vertices modulo relations, since
the killed ideal was zero there by factorization. The complement
of A₀ is now Q-closed. Thus on A₀ the normalized dimension matrix
is the inverse of the principal mesh, retaining degree-two marks
when both endpoints remain. Every nonzero entry has order at
most 2(|A₀|−1) by cofactors with denominator of constant term one.
This proves (11). No repetition test or cap on the total run is
needed. The empty A₀ gives no hits. The argument works also when
only some of the original sources are grounded.

## 8. Prescribed external projective-injectives

The bijection preserves membership of every label in P ∩ I.
Indeed membership in the hull of T there is exactly membership
in T, by the identity path between boundaries or by (1). Hence
one may prescribe the entire set of deleted projective-injectives
on the two sides.

In particular the three aggregate identities in
[Problems A, B, C](../../op-invariance/OPEN-PROBLEMS-EXACT.md)
all follow. To see the extra refinement directly, use the core and
adjoin just one projective-injective vertex q, joined by the paths

    τy → q → y

for all y indexed by the given door U. Prescribe q as deleted.
For every core occupancy the hit test is precisely the one
with door U. Indeed until a core hit, the first positive mass
at a label of U reaches q on the next step and cannot be
cancelled. An enlarged guard for the subtraction at such a
label could change the run only after that hit. This is the
[exact all-fail argument](../../op-invariance/notes/2026-07-28-210107-cap-free-core-door-reduction.md#3-exact-all-fail-lemma)
of Codex (proved/agent). Reversing exchanges each y with τy in
the door labelling. We have a bijection **at the fixed door**
preserving the core size. The reflected descriptions for a
chain or cycle use the relabellings of the cited problem list.
The result concerns the stated identities. Auxiliary conjectures
about particular expansions of their differences do not enter.

One simple form of an earlier special-family formula is worth
recording separately. With all and only inter-block orbits on
(2,L), L ≥ 3, put n = L−1. Write u₀ for the bit of the short
door a₁, w for the word on c₁,…,c_n, r for its number of ones
and k for its number of maximal zero runs. With z = 1+x, the
occupancy polynomial is

    z^{1+r} + x z^{n+1} + x z^{n+2}
      − (1−u₀) (x z^{n−r} + x² + x³(n−r+k)).

Indeed substitute in [Codex's all-interblock formula, §4](../../op-invariance/notes/2026-07-29-081321-all-interblock-two-chain-theorem.md#4-closed-door-polynomial)
(proved/agent). When u₀ = 0 the two orientation-sensitive terms
combine by 1−w₁ + #10 = k. When u₀ = 1 both correction terms
vanish. Thus it is the number of **intervals of closed doors**
on the long chain, in addition to the total number of open doors,
which matters when the short door is closed.

## Canonical implications

The full graded equivalence for finite translation quivers holds
by boundary restriction without any positivity of real evaluations.
The exact role of strict subadditivity is [finite Hom realization](2026-12-16-181649-one-strict-inequality-per-mesh-characterizes-finite-hom-realization.md)
and automatic boundary detection in (2). The ladder argument
also gives the full-rank statement, a first-hit bound and the
fixed-door refinements of the earlier OP problems.
