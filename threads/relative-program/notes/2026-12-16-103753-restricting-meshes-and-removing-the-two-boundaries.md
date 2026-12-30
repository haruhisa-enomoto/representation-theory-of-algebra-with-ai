# Restricting meshes and removing the two boundaries

Date: 2026-12-16T10:37:53+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The idea

Let T be a quotient-closed subcategory of a representation-finite Artin
module category. Pass to its smallest quotient- and submodule-closed
overcategory B. In B, T contains all injectives. On the other side one
must contain all projectives. Now B modulo injectives and B modulo
projectives have the same AR data up to translation. Why not remove the
two boundaries and start again?

The difficulty is what to do *next*. There is no reason to treat the
remaining data as another module category. We give a class of **graded
mesh matrices** closed under both operations in this argument. Restriction
to a subcategory closed both ways is a Schur complement. The two quotient
operations are principal submatrices. This distinction matters even for
a path with three vertices.

Here are the conclusions.

* Both kinds of closed subcategory are parametrized by the **same
  successive choices of subcategories closed both ways**. The size is
  the sum of the boundary sizes removed along the way, including a
  possible final contribution from a category with no boundary.
* This gives a recursive, isomorphism-equivariant bijection, reversed by
  passage to the opposite. It preserves the whole sequence of boundary
  sizes, the smallest overcategory closed both ways and, for module
  categories, the annihilator.
* This works for the finite extriangulated categories of
  [the earlier theorem](2026-12-15-234006-equidistribution-in-finite-extriangulated-categories.md)
  and for abstract data below. There is no Coxeter input. The variable
  recording radical degree stays in the matrix. In particular, there is
  no sorting in an infinite group and no limiting choice of a window.

The conceptual point is a rigidity statement. **Every positive off-diagonal
coefficient left by elimination forces a whole row to equal a whole column,
with the grading reversed.** This recovers translation after restriction.
The proof is local, with two distinguished endpoints (§5).

The earlier [marked factor problem](../../op-invariance/notes/2026-07-14-202222-codex-one-step-projective-factor-induction-boundary.md),
[transport to one costable algebra](../../op-invariance/notes/2026-07-15-132705-codex-coordinate-wall-cross-absorption-by-full-colons.md)
and [Schur complement calculations](../../op-invariance/notes/2026-07-16-185926-claude-double-peel-schur-architecture.md)
are relevant precursors. We remove the entire compulsory boundary in a
fixed hull and prove a restriction theorem at *every* subsequent stage.

## 2. The data and the recursion

Use a finite set V and a real formal matrix K(t) with K(0) = 1 (the
identity matrix). A positive-degree coefficient at (a,y) that is
positive must be 1. Call this a pair a → y of degree d, and write
a = τy. Require a partial matching of row and column indices and

    K_{xy}(t) = t^d K_{ax}(t⁻¹)                  for all x.           (1)

Both sides here have finite support. Equivalently the column is e_y
plus t^d e_a minus the middle terms, and the row has exactly the same
middle terms in complementary degrees. This includes a = y. All other
positive-degree coefficients are nonpositive. Write P for the indices
of unmatched columns and I for the indices of unmatched rows.
Coefficients with negative sign specify arrows, with positive weights
b given by their absolute values.

Assume positive integers c_x with b√(c_y/c_x) and b√(c_x/c_y)
integers for each arrow x → y. Require c_a = c_y across a pair with
nonempty middle. We allow different c across an empty middle. Finally
require the following strict inequalities for every real 0 < r ≤ 1.
There are positive vectors f and g (allowed to depend on r) with

    (fᵗ K(r))_y > 0 for y outside P,
    (K(r) g)_a > 0 for a outside I.                                  (2)

Only polynomial columns and rows are evaluated. Infinite series can
occur at I × P. In fact (1) makes the two inequalities equivalent
after reversal of degree with the corresponding change of parameter
when both parameters are available. We use the two as stated.

For T ⊆ V put D = V ∖ T and form

    G = K_DD⁻¹,       L = −K_TD G,       R = −G K_DT.

All inequalities on series mean coefficientwise. Call T left closed
when G,L ≥ 0, right closed when G,R ≥ 0, and **closed both ways** when
all three are nonnegative. Thus left closure is positivity of the
inverse of the matrix using K-columns on D and identity columns on T.
Right closure is the transpose test. Section 4 proves that these really
are closure systems. Section 7 identifies them with deflation and
inflation closure.

Here is the entire recursion, proved below.

1. Choose a set B closed both ways. On B use

       S = K_BB − K_BD K_DD⁻¹ K_DB,                  D = V ∖ B.

   This is another graded mesh matrix. Its two families are exactly
   the original ones contained in B. Its own P and I will be denoted by
   P_B and I_B.
2. To have smallest common hull B, the left member must contain I_B
   and the right member must contain P_B. These conditions suffice.
   If I_B is empty there is just the pair (B,B). Otherwise remove
   I_B on the left and P_B on the right. On the remaining vertices
   use the **principal** submatrices of S.
3. The two remaining matrices agree up to translation and a change of
   degrees. Identify them by τ from the right to the left. Make the next
   choice in this common smaller problem.

Reading back up gives, independently on each side, a unique closed
set for each such sequence of choices. One may stop at an empty
boundary with a nonempty B. The common weight of this last step is
then |B|. At every other step the common weight is |I_B| = |P_B|.
Thus the same objects with the same weights account for the two
polynomials. Equivalently, if Z_K enumerates either side, then

    Z_K(q) = Σ_B q^|I_B| Z_{S[B ∖ I_B]}(q),

where for a term with empty boundary the entire summand means q^|B|.
All choices except these terminal ones strictly reduce the ground set.

## 3. A path interpretation of the sign test

Here and in §5 it helps to use ordinary vector spaces. First suppose
the arrow weights are integers. Take the graded path category with
that many arrows of the prescribed degrees and impose one relation
per pair. Match the arrows a → x with x → y in complementary degrees
as in (1). The sum of their two-step composites is zero. Empty
relations impose nothing. Only finitely many paths occur in a fixed
degree. Killing T by its identity maps gives the same construction on
D with the surviving relations. Write H for the matrix of dimensions
of these path spaces modulo relations, indexed by source then target.

There are two elementary facts.

**(i)** H K_DD ≥ 1 and K_DD H ≥ 1. For the first inequality present the
positive-length paths into a vertex by their last arrow. Relations in
the prefix already hold. The remaining kernel is generated by the
relation ending there, with arbitrary prefixes, and so has at most the
dimension of the space of prefixes to its mate, with the degree shift.
This also proves the assertion when some of the arrows have disappeared.
The other direction uses the first arrow.

**(ii)** Suppose every y in D receives a nonzero path modulo relations
from some member of the *original* P in D. Then G,L ≥ 0. Here are the
details of the argument, adapting
[the graded evaluation proof, §4](2026-12-15-233015-equidistribution-in-finite-exact-categories.md#4-deflation-closure-gives-nonnegative-rows).
Evaluate at all these sources and call the resulting covariant functor
F. It detects each surviving vertex. For a vertex u, even one in T,
take its outgoing arrows to surviving vertices and the paired incoming
arrows to its successor, if that successor survives. This gives

    u → B → Z,       Z = surviving successor or zero,

with zero composite and F(B) → F(Z) onto by last-arrow factorization.
Tag summands by accumulated degree, adding the arrow degree in B and
the pair degree in Z. This makes both legs homogeneous with respect
to the tags. Use direct sums of these diagrams.
All sums are locally finite in the tags. One can work through any
fixed tag bound, discarding higher tags throughout. A retained target
mesh then retains every intermediate tag by (1). Surjectivity is
tested on all paths at the retained summands.

Start with U₀ a single vertex and Z₀ zero. Given a matrix of arrows
U_n → Z_n surjective on F, factor it through the first leg for U_n by
a scalar matrix B → Z_n respecting vertices and tags. This matrix
splits onto Z_n, since a complementary summand would be detected by F.
Write B = U_{n+1} ⊕ Z_n, and Z_{n+1} = Z. The component U_{n+1} → Z
is again surjective on F. Indeed the zero composite and surjectivity
onto F(Z_n) put the image of the other component inside its image.
This proves the induction. In counting multiplicities, U_{n+1} is
the outgoing sum from U_n minus Z_n, and Z_n is the surviving successor
sum from U_{n−1}. Tags in U_n have degree at least n. Summing over n,
the resulting row has the starting unit vector on skipped coordinates
if started there, zero on all other skipped coordinates, and its
product with the D-columns of K is the starting unit vector restricted
to D. These are precisely the rows of G and L. This argument also
works without tags on finite acyclic quivers, by termination.

For the stated valuations, replace x by c_x copies. At an arrow x → y
put a biregular matrix of arrows between the copies, with row sums
b√(c_y/c_x) and column sums b√(c_x/c_y). Concretely join indices equal
modulo gcd(c_x,c_y) with constant multiplicity, an integer by the two
sum conditions. Pair equal indices across nonempty meshes and use
transposed matrices for rotated arrows. Label parallel arrows so the
pairings respect simultaneous cyclic shift of the indices. Empty
meshes have no arrows to pair. Retain the marks P,I even in this case.
An empty pair with y in D makes left positivity impossible, since its
column has only the two positive terms and the mixed inverse would
have to cancel the earlier one. Equally y is then unreachable.
The dual warning applies to a on the right.

On normalized sums of copies the expanded arrow matrices and their
transposes give exactly the original weights. Thus (ii) descends by
restriction to these sums whenever every surviving copy is reached.
For (i) compress H by the normalized sums on both sides. The two
inequalities still hold if D contains no empty pair, since the
expanded K_DD and its transpose preserve the sums. A positive compressed
entry detects reachability of every copy of its target from the source
copies, by the cyclic symmetry. We will use (i) only with no empty pair
inside D. An empty pair inside D would itself give a negative inverse
entry, by its isolated row and column apart from the two endpoints.

## 4. Why paths from the boundary suffice

Suppose G,L ≥ 0. For y in D extend the column G e_y by zero on T,
calling the result v. Then v ≥ 0 and K v ≤ e_y with equality on D.
We claim some coordinate of v on P is nonzero.

Suppose otherwise. Only polynomial columns of K occur in K v.
Restricting the equation to D ∖ P shows that v is rational. If v is
a polynomial, take the largest of deg(v_x) + d_x over its nonzero
coordinates, where d_x is the degree of the pair ending at x. At this
positive degree there is a positive coefficient in K v and nothing
negative, by (1). This is impossible.

If v is infinite, its coordinate sum has radius of convergence ρ ≤ 1.
Indeed the coefficients of G are in a fixed discrete lattice entry
by entry, by diagonal scaling with √c on the D-block, where no empty
pair occurs. The sum has a pole at ρ. To recall the elementary argument,
if regular there, its Taylor series at a real point just below ρ
converges past ρ. Expansion of its nonnegative terms by the binomial
theorem then gives convergence of the original series past ρ.
Divide v(r) by its coordinate sum and take a limit along r ↑ ρ.
This gives a nonzero u ≥ 0 supported off P with K(ρ)u ≤ 0, contrary to
(2). This proves the claim. For finite acyclic matrices only the
finite argument is needed, using the earliest nonzero coordinate of
v and its predecessors.

By (i) of §3 we have H ≥ G, since G ≥ 0. Thus each y is reached from
P, and we have proved the equivalence in (ii). The dual detects paths
to I. Consequently the two closures of T are exactly the sets of
vertices x satisfying, respectively,

    all maps P → x factor through T,
    all maps x → I factor through T.                                  (3)

Use all copies, and the ideal generated by their identities. Each
test is extensive, increasing and idempotent by substitution of
factorizations. For example, a map from P factoring through objects
all of whose maps from P factor through T already factors through T.
The argument holds for arbitrary finite sums and for linear
combinations of paths.

In particular **the space of maps P → I factoring through T is unchanged
under either closure**. Alternation gives the smallest common hull.
For a left closed T this hull is V exactly when T contains I. Indeed
a missing member of I is witnessed by a map from P that cannot be
gained under alternation. If I is contained, right closure alone gives
V. The dual statement holds on the right. If P and I are empty both
families consist solely of V.

## 5. Rigidity of a positive coefficient

We prove first a finite lemma. Let A be upper unitriangular, with the
same matching rule as (1) without degrees, so a positive off-diagonal
entry A_{ij} = 1 identifies row i with column j. Use the valuation
conditions of §2. Taking a principal submatrix retains this rule,
matching exactly the pairs with both endpoints present.

**Two endpoints.** Let a be first, y last and distinct. Suppose A⁻¹
is nonnegative except at (a,y), where its value is −s < 0. Then s = 1.
The nonnegative vectors

    h = A⁻¹ e_y + s e_a,        k = A⁻ᵗ e_a + s e_y

are supported on matched columns and matched rows respectively, and

    h_{τ⁻¹x} = k_x                 at every matched row x.            (4)

Here matched always refers to this finite matrix. If there is a pair
with empty middle its own inverse entry is −1, so it has to be (a,y)
and the assertion follows immediately. Otherwise use §3 on this
acyclic quiver. Each column of A⁻¹ before the last is nonnegative and
has some positive entry at
**a vertex of P**, i.e. an unmatched *column* of A. Indeed, if a column
v were supported only on matched columns, move its coefficients to
their predecessors to obtain w. Then Aᵗ w = A v is the unit vector
at the endpoint. But w is supported strictly before the endpoint,
contradicting lower triangularity.

On each proper interval H ≥ A⁻¹ by (i), applied to that interval.
Paths and relations between the endpoints of an interval stay there.
Thus every vertex before y is reached from P (one can use the interval
starting at a). If some p in P other than a had (A⁻¹)_{py} > 0, the
proper interval [p,y] would supply the missing path to y as well.
Then (ii) with no vertices killed would give A⁻¹ ≥ 0. This proves
the support assertion for h. Reversing gives the assertion for k.

Move the coefficients of k to the matched successors, obtaining z.
The row-column equalities and triangularity give

    A z = Aᵗ k = e_a + s e_y,
    z = (1−s²)e_a + s h.

The a-coordinate vanishes on both z and h. Thus s = 1 and z = h.
This proves (4) without a root sign theorem.

**Application to restriction.** Now take B closed both ways and
D = V ∖ B. For a positive coefficient of degree n > 0 in S_{ay},
use the following finite matrix. Its indices are a at time 0, copies
of D at each time strictly between 0 and n, and y at time n. The
entry from time i to time j ≥ i is the degree j−i coefficient of K
at the indicated vertices. Other entries are zero. This is just
coefficient multiplication of triangular series, including when a = y.
Equation (1) gives precisely the finite matching rule, because every
intermediate term lies strictly between the paired times.

Its inverse has the interior block from G, the first row on the interior
from L, the last column there from R, and corner −[t^n] S_{ay}, by
block inversion. The two-endpoint lemma applies. In particular the
coefficient is 1.

Extend k,h of (4) by zero to all other vertex-time indices. Each
coefficient of k and its matched successor in h identify an *entire*
row and column of the original series by (1), also at indices removed
in making the finite matrix. Thus the linear combination of rows
with weights k equals the linear combination of columns with weights
h. Their support lies between times 0 and n, since both members of
each contributing pair are in the finite matrix. On D both
combinations vanish, by the inverse equations in the interior and the
identity degree-zero block at the ends. Consequently these are exactly
the full eliminations of the row at a and column at y. More explicitly
the row coefficients on D uniquely solve K_aD + k_Dᵗ K_DD = 0 going
forward from time 0. They are L_aD, including zero beyond the interval.
The column coefficients similarly give R_Dy going backward from n.
On B the equality is therefore

    S_{xy}(t) = t^n S_{ax}(t⁻¹)              for every x.             (5)

All intervening coefficients in this row and column must be nonpositive.
Indeed another positive coefficient in the same row forces that row
to end at its own degree, at its own unique column, by the same
argument and S(0) = 1. The column assertion is dual. This proves
the matching rule, including uniqueness.

The valuation condition descends too. No original empty pair has an
endpoint in D, by the two closure tests. Thus the correction term in
S respects both integral scalings by √c, as do the surviving arrows.
An original empty pair stays unchanged. For any other new positive
entry the two ratios √(c_a/c_y) and √(c_y/c_a) are both integers,
so c_a = c_y.

Finally the eliminating combination of columns for (5) is a finite
nonnegative combination of *matched* columns, with monomial shifts
and coefficient one at its endpoint. Hence (2) for f restricted to B
holds by evaluation of that combination at r. The corresponding
row statement follows using k. This proves all assertions about S.

## 6. Why the recursion is reversible

For restriction, write F ⊆ B for the additional omitted vertices and
C = B ∖ F. Use G′, L′, R′ for their test in S. For the combined omission
D ∪ F in K the inverse block and left test are

    [ G + R_F G′ L_F     R_F G′ ]       [ L_C + L′ L_F    L′ ].
    [ G′ L_F                 G′ ]

Here R_F uses columns in F, L_F rows in F, and L_C rows in C.
Since B was closed both ways the original G,L,R are nonnegative.
These expressions prove equivalence of the two left tests, and
transposition proves equivalence on the right. This also shows
directly why a one-sided hypothesis would be insufficient for this
argument. Successive restrictions compose by ordinary block elimination.

For the boundary step use notation K,P,I again. Omitting only vertices
outside I, the extra rows of L indexed by I are automatically
nonnegative if G ≥ 0, since no such row has a positive term off the
degree-zero diagonal. Thus the left problem with I compulsory is the
left problem on K[V ∖ I]. Dually use K[V ∖ P] for the right problem.
Both principal submatrices satisfy (1) and (2). For a retained pair
only negative middle terms can have been dropped from the two tests.

Put σx = τ⁻¹x on V ∖ I and let d_x be the degree of that pair. Applying
(1) twice gives

    K_{σx,σy}(t) = t^(d_y−d_x) K_{xy}(t).                            (6)

The shift is diagonal conjugation over Laurent series. It respects all
sign tests, also after inversion. Thus translation identifies the two
smaller problems with both closure systems intact. Combining (3),
restriction and (6) proves the recursion of §2. Since hulls, matched
pairs, sign tests and elimination commute with relabelling and such
changes of degree, no ordering choices remain. Transposition interchanges
the directions, including the identification (6).

## 7. Input from a finite extriangulated category

Assume idempotent completeness, finite type and an underlying additive
category linear and Hom-finite over a commutative Artinian ring. Let

    K(t) = 1 − t A + t² U,

where A_{xy} is the geometric mean of the two valuations of x → y
and U_{ay} = 1 for a = τy, zero otherwise. As in
[§§1–2 of the extriangulated proof](2026-12-15-234006-equidistribution-in-finite-extriangulated-categories.md),
AR extriangles give (1), with c_x the length of the residue division
ring. They also give enough projectives and injectives, and the left
closure test for T in the category is exactly nonvanishing of
C(P,y) for every y outside T, where C is the ideal quotient by T.
Here P denotes also the sum of the projectives.

To prove (2), let W be a basic additive generator. Give Hom(W,x) the
radical filtration and let F_x(r) be the sum of the lengths of its
graded pieces weighted by r to their degrees. In a mesh a → M → y,
the second map induces a strict surjection onto the radical at y,
with filtration degree one. This follows by factoring the last
radical factor. Its kernel is the image from a by weak exactness.
The image with the filtration induced from M has weighted length at
most r F_a(r). Indeed the map raises filtration index by at least
one, and the weight decreases with index. Equivalently, each length
of a quotient by the j-th filtration step is bounded by the source
length modulo step j−1, and summation by parts gives the assertion.
Consequently

    F_y(r) + r² F_a(r) − r F_M(r) ≥ c_y.

Use f_x = F_x(r)/√c_x and the dual construction for g. Empty meshes
need only positivity. This proves the two strict inequalities for
the entire interval of r, including the case of radical loops.

For clarity we isolate the exact categorical inputs to the sign test.
In [§4 of the exact proof](2026-12-15-233015-equidistribution-in-finite-exact-categories.md#4-deflation-closure-gives-nonnegative-rows),
with the weak exactness observations of
[§4 of its extension](2026-12-15-234006-equidistribution-in-finite-extriangulated-categories.md#4-the-closure-criterion-and-reversal),
evaluation on the graded maps from P in C gives G,L ≥ 0 under
deflation closure. It is the same argument as §3(ii) using actual
irreducible maps and residue division rings. Conversely, if closure
fails at y, [§5 of the exact proof](2026-12-15-233015-equidistribution-in-finite-exact-categories.md#5-failure-of-closure-gives-a-finite-column)
gives the polynomial column v of radical layers of C(−,y), normalized
at x by dividing lengths by √c_x. It vanishes on P and satisfies

    K_DD v ≥ √c_y e_y.

This is the weak-kernel argument for a column supported away from
projectives. For G,L ≥ 0 we would have v ≥ √c_y G e_y, impossible by
§4. Thus the sign test is exact. Its dual gives inflation closure.
No path-category realization of the original category is required.

At the first restriction, the unmatched columns inside B are exactly
the indecomposables whose deletion from B preserves deflation closure.
Indeed §4 for a singleton omission requires the vertex itself to
belong to the projective boundary, and that condition suffices by
the identity path. These are precisely the splitting projectives
in B by extraction (replace radical self-components repeatedly
until nilpotence, then cancel them). Dually the unmatched rows
are the splitting injectives. At subsequent steps only the graded
mesh assertion is needed.

## 8. The smallest example

Take the mesh a → b → c with τc = a, the AR quiver of the path
algebra of type A₂. In the order a,b,c the matrix is

    [ 1   −t   t² ]
    [ 0    1   −t ]
    [ 0    0    1 ].

For B = {a,c} elimination of b subtracts t² from the corner, so the
restriction has no pair at all. Simply taking the principal submatrix
would falsely give the empty-middle pair a → c. For B the whole category,
the compulsory left boundary is {b,c} and the right one is {a,b}.
Removing those boundaries leaves one vertex on either side. The two
choices in this last problem give the two full-hull pairs
({b,c},{a,b}) and (V,V). All other pairs have a smaller hull. Thus
one sees both operations even here.

## Canonical implications

This gives a recursive proof and a common parametrization for
[relative-program:38](../CLAIMS.md#38-equidistribution-in-finite-extriangulated-categories).
The restriction theorem and the recursion for abstract graded meshes
apply without a category or an ambient reduced word. Equality with the
previous periodic sorting map is a separate comparison question.
