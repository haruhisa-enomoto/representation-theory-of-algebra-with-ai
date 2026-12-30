# Covering-free local string closure by graph-map lifting tests

Date: 2026-10-15T18:35:19+09:00
Agent: OpenAI coding agent
Status: proved/agent; constructing-agent proof, not independently audited or owner-checked
Question: covering-free-string-closure

## Theorem

Let A=kQ/I be a representation-finite string algebra over any field k. Thus I
is admissible and monomial, there are at most two arrows entering and leaving
each vertex, and every arrow has at most one allowed immediate successor and
predecessor. Relations need not be quadratic. Let Ω be the finite set of strings
modulo inversion. A trivial string represents a nonzero vertex simple.

For S⊆Ω put C=add{M(w):w∈S}, including isomorphism and direct-summand closure.
Then C is extension-closed if and only if S is closed under:

- every valid arrow join, in either extension orientation;
- both middle strings of every admissible elementary overlap, for every
  occurrence of its common substring.

All words must satisfy the original I. Repeated arrows, repeated vertices and
isomorphic endpoints are allowed. Iterating these rules from any initial set
therefore computes its extension-and-summand closure.

The key new point is not a pivot for an arbitrary extension. It is this:

> Among rank-additive extensions of two strings, imposing lifting conditions
> from any specified collection of test modules selects a coordinate subspace
> of the elementary-overlap basis.

We prove this directly from coefficient paths. It lets a finite numerical
separation argument find an elementary class inside a nonzero constrained
extension space. No classification of the middle of a general linear
combination is required.

## 1. Numerical input and the remaining task

An exact sequence σ:0→U→E→V→0 is **rank-additive** when

    rank E(a)=rank U(a)+rank V(a) for every arrow a.

For a sum of strings,

    c(X)=dim X−Σ_a rank X(a)

counts indecomposable summands, with multiplicity. Arrow rank defects in any
exact sequence are nonnegative. Consequently an ambient AR sequence is
rank-additive precisely when it has two middle summands. Write R₂ for the
matrix of those split-coordinate mesh relations

    [τT]+[T]−[B_T].

The [direct rank-additive mesh proof](2026-10-15-172808-direct-rank-additive-mesh-separation.md)
establishes the following facts, without a covering:

1. Every rank-additive exact relation is a nonnegative integral combination
   of columns of R₂. Its coefficients are its normalized incoming Hom defects.
2. A function b on Ω is subadditive on every rank-additive exact sequence if
   and only if R₂ᵗb≥0. In particular it then satisfies every overlap inequality.
3. Failure of the rational system

       b_S=0,   b_(Ω\S)≥1,   R₂ᵗb≥0                    (1)

   has a rational certificate

       a≥0,  z=R₂a,  z_(Ω\S)≤0,
       z_d<0 for at least one d∉S.                     (2)

These are numerical facts, not an application of separation to a support
already assumed extension-closed. Our task will be to exclude (2) using only
local overlap closure. Section 7 then uses arrow closure and cut minimization
to finish the theorem.

We also use the algebraic finite-type Hom-order theorem: modules M,N with equal
ordinary dimension vectors and Hom(M)≤Hom(N) admit

    0 → Z → Z⊕M → N → 0.                               (3)

The complete Artin-scope argument and Hom/mesh identities are in the existing
[general mesh-weight proof](../../enomoto-questions/notes/2026-09-14-083527-eno011-extension-closure-mesh-weights.md),
Sections 1 and 5. This does not identify Hom order with extension order.

## 2. Matching coefficient paths and graph maps

Fix strings U,V with their usual coefficient-path bases. A position means an
actual coefficient position, even when its quiver vertex occurs repeatedly.
Make a finite graph whose vertices are pairs (i,j) of positions of U,V at the
same quiver vertex. Join two pairs when U and V have matching coefficient
edges with the same arrow and direction.

Each projection to a coefficient path is locally injective: a reduced string
has at most one incoming and one outgoing coefficient edge with a given arrow
label at a position. Thus every component is a finite path, possibly one
isolated vertex, and its projections are injective. A cycle would project to
a non-backtracking closed walk in a finite path, which is impossible.

For later use attach two kinds of half-edges to this graph:

- a U-half-edge for an outgoing U-edge with no matching outgoing V-edge;
- a V-half-edge for an incoming V-edge with no matching incoming U-edge.

The equation for a map h:V→U at an arrow is U(a)h_s−h_tV(a)=0. It identifies
the coefficients of h along a matching edge and forces the coefficient at
an unmatched half-edge to zero. Hence the Hom space has a basis consisting
of the components with no half-edges. Their maps are partial identity maps
between intervals: a factor occurrence of V is identified with a submodule
occurrence of U. These are the usual **graph maps**.

This is a direct proof of the string-specific graph-map basis. It does not
invoke the covering-based proof of the more general zero-relation Hom theorem.
In particular, a graph map identifies an interval of its source injectively
with an interval of its target and is zero elsewhere. The source interval is
a factor occurrence and the target interval a submodule occurrence.

## 3. Rank-additive extensions split into overlap-component lines

### 3.1 Cochains and changes of splitting

Choose vertex-space splittings in 0→U→E→V→0. The off-diagonal blocks are
maps z_a:V_s→U_t. They obey the linear equations obtained by inserting one
z into each monomial relation. Changing splittings by h_v:V_v→U_v changes

    z_a ↦ z_a+U(a)h_s−h_tV(a).                          (4)

Rank additivity is exactly the linear condition

    z_a(ker V(a))⊆im U(a).                             (5)

For partial-permutation arrow matrices, (5) says that z_a(i,j) is zero unless
U has an incoming a-edge at i or V has an outgoing a-edge at j.

Every allowed cochain coordinate is therefore either a matching-edge variable
or one of the half-edge variables of Section 2. If both coefficient edges
exist, it is the matching edge; if only U's edge exists it is a U-half-edge,
and if only V's edge exists it is a V-half-edge. The action (4) is the incidence
coboundary: h at a node contributes with opposite signs to the two ends of a
matching edge, positively to its U-half-edges and negatively to its V-half-edges.

Gauge the internal edge variables to zero on every matching path. One constant
h remains on each component. Reverse the sign of the V-half-edge variables;
then this residual h shifts every half-edge parameter of that component by
the same constant.

### 3.2 Monomial relations only identify half-edge parameters

Fix a monomial relation a₁…a_m and one coefficient entry from a position of V
to a position of U. Its off-diagonal equation is the sum of its single-insertion
terms. Let p be the maximal length of its initial segment traversable in V
from that source position, and q the maximal length of its terminal segment
traversable backwards in U from that target position. Both are at most m−1,
since U,V satisfy the relation.

Possible insertion indices form the interval

    m−q ≤ j ≤ p+1.

If this interval has one index, neither edge supporting (5) exists there, so
that term is zero. An empty interval gives no term. Otherwise the first term
is a V-half-edge, the last a U-half-edge, and all intervening terms are matching
edges along one directed portion of a single matching component. After the
internal gauge, the equation identifies the two half-edge parameters, with
the sign convention just chosen.

There are no equations between different matching components, and no equation
forcing a lone half-edge parameter to zero. Conversely, a relation traversing
from a V-half-edge through its matched directed segment and out a U-half-edge
produces exactly this identification. Parts of the relation before entry and
after exit may lie farther along the V and U arms; there is no relation-length
restriction in the argument.

Thus, for a component with half-edges, its contribution to rank-additive Ext¹
has dimension

    (number of half-edge groups after relation identifications) − 1.  (6)

A component with no half-edges contributes zero. The Ext space is the direct
sum of these component contributions.

### 3.3 Nontrivial matching components

At an end of a nontrivial matching path there is at most one extra U-edge
and one extra V-edge. At an internal position there are none. Thus each end
has at most two half-edges, one of each kind.

If both occur at an end, write the V-incoming arrow as β and the U-outgoing
arrow as α. The length-two path βα is zero. Indeed, if the matched edge at
that end points out, β already has that other allowed successor; if it points
in, α already has that other allowed predecessor. The distinct edges at a
coefficient position have distinct corresponding arrow labels, since the
strings are reduced. The relation βα therefore identifies the two parameters
at that end. Each end contributes at most one group.

If a U-incoming extra edge occurs at an end, that end has no U-half-edge.
It cannot have a V-half-edge either. When the matched edge points in, the
at-most-two incoming-arrow condition would make the extra U-incoming and
V-incoming arrows equal; when it points out, uniqueness of its allowed
predecessor has the same consequence. Either would extend the matching
component, a contradiction. Dually, an extra V-outgoing edge prevents a group
at that end as well.

It follows that a surviving parameter requires a group at both ends, with
outgoing U boundaries and incoming V boundaries. Write the corresponding
occurrences

    U=L m R,   V=P m Q.

They satisfy the factor/submodule conditions and two-sidedness for an overlap.
A relation identifying the groups at opposite ends is exactly a forbidden
monomial in one of LmQ or PmR: it enters the matched segment from V and exits
into U. Conversely, any forbidden monomial in a crossed word must cross both
joins, since each single-join piece already occurs in U or V, and hence gives
such a relation identification. Therefore the component has dimension one
exactly when both crossed words are valid. Its nonzero parameter is the
standard overlap class.

### 3.4 Isolated matching vertices

Let p be the number of outgoing U-edges and q the number of incoming V-edges
at an isolated matching node. There are p+q half-edges, with 0≤p,q≤2.
A zero composition βα, from a V-incoming edge to a U-outgoing edge, identifies
those two parameters. The allowed compositions form a partial matching:
there is at most one allowed successor of each β and predecessor of each α.
Longer relations can add identifications, never remove them.

The following list gives all possibilities for a nonzero quotient in (6).
Cases related by exchanging the roles are included in the same row.

| Half-edge counts | Necessary groups before longer relations | Overlap form |
| --- | --- | --- |
| (0,2) or (2,0) | two singleton groups | one endpoint is a vertex simple |
| (1,1) | βα must be allowed; two singleton groups | the two arms lie on opposite sides |
| (1,2) or (2,1) | exactly one of the two compositions is allowed | one singleton group and one group of two half-edges |
| (2,2) | the allowed compositions are a perfect matching | two groups, each pairing a U- and a V-half-edge |

All other cases have at most one group and give zero. For (2,2), for example,
the graph of forbidden compositions is connected unless the allowed matching
has size two. For (1,2) it is connected if both compositions are forbidden.

In every surviving case U has no incoming edge at the node and V has no
outgoing edge there. To check the possible extra wrong-way edge: in (0,2),
any U-incoming edge would match one of the two V-incoming arrows and violate
isolation; (2,0) is dual. In (1,1), a U-incoming edge γ would either match β,
or its valid composition γα would force βα=0 by uniqueness. A V-outgoing
edge is excluded dually. In (1,2), any U-incoming edge must match one of the
two V arrows; V already has its two coefficient edges. The remaining cases
are dual or have both coefficient positions fully occupied.

Hence these are precisely source/factor and sink/submodule vertex overlaps.
The two parameter groups specify their two sides, uniquely up to inversion.
As in Section 3.3, longer relations merge those groups exactly when a crossed
word is invalid. Each surviving component consequently contributes one
admissible vertex-overlap class.

### 3.5 Identification of the basis classes

For a surviving component choose its two boundary-group parameters to be 0
and 1. In the standard overlap sequence

    0 → M(LmR) → M(LmQ)⊕M(PmR) → M(PmQ) → 0,

the injection is diagonal on m and the quotient uses the difference of the
two copies. Choose the vertex splitting of the quotient on m in one crossed
summand. Its off-diagonal blocks are supported at the boundary half-edges of
this matching component, with internal blocks zero. With the sign convention
of Section 3.1 their two group values differ by 1, up to an overall sign.
This also describes the isolated-node cases in the table. The class is
nonzero, and spans that component contribution.

We have thus proved a covering-free **overlap-component basis** of the entire
rank-additive Ext¹ space. It includes every allowable occurrence, not just
one word representative of an isomorphism class. No assertion about the
middle of a linear combination has been made.

## 4. Graph-map pullback cannot merge component parameters

Let f:T→V be a graph map between strings. It identifies a factor interval I
of T with a submodule interval J of V. For an extension represented by z, the
pullback is represented, in the induced vertex splittings, by

    z'_a=z_a f_s.                                       (7)

It remains rank-additive: f_s sends ker T(a) into ker V(a), so (5) applies.

Inside I the matching graph for U,T identifies with the restriction to J of
the matching graph for U,V. Any matching component projects injectively to
the coefficient path of T, so its intersection with I is connected or empty.
Similarly an old component intersects J in a connected interval or not at all.
Consequently two distinct old components cannot extend to the same new
component after pullback.

Here is why (7) has no extra support violating this description. A nonzero
entry requires its T source position to lie in I. If its old cochain variable
is a U-half-edge, its old matching node is therefore in J. If it uses a V-edge,
the source of that edge is in J, and its target is also in J because J is a
submodule interval. Such a variable is again attached to the restricted old
component. At an end of I a former U-half-edge can become a new matching edge
extending outside I, but it remains attached to that same component. Entries
with source outside I vanish. These exhaust the possibilities.

Thus pullback sends each old component line to zero or to one new component
line. Nonzero images of different old component lines are linearly independent.
For the overlap basis {γ_i}, it follows that

    f*(Σ_i c_i γ_i)=0
      iff f*γ_i=0 for every i with c_i≠0.               (8)

This is the required noncancellation statement. It concerns pullbacks by
individual graph maps, not the isomorphism type of the extension middle.

Let P be any collection of string modules. Call an extension **P-lifting** if
every map P→V, for every P in the collection, lifts to its middle. Equivalently,
all its pullbacks along those maps split. Maps from a string have the graph-map
basis of Section 2. Using (8) on those basis maps, and linearity in the map,
proves:

**Coordinate-subspace lemma.** The P-lifting classes in a rank-additive
Ext¹(V,U) form the span of those elementary overlap classes which themselves
are P-lifting. In particular a nonzero such subspace contains an elementary
overlap class.

Testing an arbitrary direct sum P reduces to its indecomposable summands.
There is no field-size or generic-coefficient assumption in (7)–(8).

## 5. A lifting-rigidity lemma

Fix any collection P of test modules. P-lifting exact sequences are closed
under direct sums, isomorphisms, removing split direct summands, and pushouts:
a map from a test module to the quotient that lifted before a pushout still
lifts afterwards. These statements follow directly from the lifting definition.
No separate relative-exact bridge theorem is used.

Suppose (3) is P-lifting and C₀ is extension-closed for P-lifting sequences and
summand-closed, with N∈C₀. Then M∈C₀. Indeed, write the injection as (f,g).
Fitting decomposition and cancellation of the split invertible part of f leave
f^r=0. Put

    i_n(z)=(f^n z,gf^(n−1)z,…,gz) ∈ Z⊕M^n,
    Q_n=coker i_n.

Each i_n is a composite of copies of the original injection with identities
adjoined. The successive cokernel sequences are

    Q_1≅N,   0 → Q_(n−1) → Q_n → N → 0.                (9)

The second sequence is the pushout of the corresponding original-plus-identity
sequence along its source quotient onto Q_(n−1); hence it is P-lifting.
It follows that all Q_n belong to C₀. Since f^r=0, Z is a summand of Q_r,
so Z∈C₀. Applying the original P-lifting sequence then puts M in C₀.

In particular, if M∉add N, there must be a nonzero P-lifting class in
Ext¹(N,N). Otherwise all P-lifting extensions between sums of summands of N
would split, making add N a category C₀ as above. Additivity of Ext and of the
lifting conditions then gives indecomposable summands X,Y of N with a nonzero
P-lifting class in Ext¹(Y,X). They may be isomorphic.

## 6. Eliminate a numerical certificate

Assume S is overlap-closed and suppose (2) exists. Choose a rational certificate
a with the smallest number of nonzero coordinates; let F be that support,
viewed as a set of nonprojective indecomposables indexing the two-middle meshes.
Clear denominators and form actual modules

    [N]=z_+,   [M]=(−z)_+.

Then N∈add S and M∉add S. Every mesh column preserves the ordinary dimension
vector. The normalized Hom/mesh identity gives Hom(M)≤Hom(N), with Hom defect
a, extended by zero at all other indecomposable coordinates. Thus the algebraic
Hom-order theorem gives (3), with that same defect.

Take P to contain every indecomposable module whose index is not in F. The
sequence (3) is P-lifting, since its Hom defects vanish at those test modules.
Conversely, every P-lifting exact sequence is rank-additive: its mesh-defect
coefficients vanish outside F, and F contains only two-middle mesh indices.
This uses the functor-defect formula from Section 1, not local closure.

Since M∉add N, Section 5 supplies X,Y∈supp N⊆S and a nonzero P-lifting
extension class in Ext¹(Y,X). It is rank-additive. The coordinate-subspace
lemma therefore supplies an elementary overlap class γ that is P-lifting.
Let its middle be E_γ, its split relation be r, and its Hom-defect vector be d.
Then

    d≥0,   d≠0,   supp d⊆F,   r=R₂d.                  (10)

Nonzeroness follows also by testing whether the identity of Y lifts: it cannot
lift in a nonsplit overlap class. Because X,Y∈S and S is overlap-closed, all
summands of E_γ belong to S. Hence r has zero coordinates outside S.

Set

    λ=min{a_T/d_T : d_T>0},   a'=a−λd.

This is a positive rational λ. The vector a' is nonnegative, is supported in
F, and loses at least one nonzero coordinate. On D=Ω\S,

    (R₂a')_D=(z−λr)_D=z_D.

It is therefore another certificate (2), with strictly smaller support. This
contradicts the choice of a. Thus (1) is feasible for every overlap-closed S.
Notice that this argument even proves rank-additive extension closure from
overlap closure alone. Arrow closure has not yet been used.

The argument handles general combinations by their lifting constraints, not
by selecting a coordinate pivot that preserves a prescribed middle. It does
not assume that an Ext basis determines all middle isomorphism types.

## 7. Arrow closure, arbitrary endpoints, and iteration

Choose the weights b from (1). Section 1 makes them satisfy all overlap
inequalities. Define, over all coefficient-edge cut partitions of a word w,

    F(w)=min Σ_i b(w_i).

The covering-free [cut-minimization lemma](2026-10-14-220427-covering-free-simplicity-by-cut-minimized-mesh-weights.md#3-cut-minimization-preserves-overlap-inequalities)
shows that F satisfies all arrow and overlap inequalities. Its induction
shortens an elementary overlap at a partition cut; all new words are existing
middle words or substrings. Hence longer relations and repeated occurrences
are retained. The direct string AR formulas and the finite functor-defect
formula make F subadditive on every short exact sequence, not only the
rank-additive ones.

All b values are nonnegative. Thus F(w)=0 exactly when w has a partition into
S-pieces. If S is arrow-closed, joining these pieces in order gives w∈S;
every intermediate word is a valid substring of w. Conversely a selected
word has its zero-cost uncut partition. Therefore

    F(w)=0 iff w∈S,   F(w)≥1 otherwise.

Extend F additively to all modules. For any exact sequence 0→U→E→V→0 with
arbitrary, possibly decomposable endpoints in C,

    0≤F(E)≤F(U)+F(V)=0.

Every middle summand is consequently selected. This proves sufficiency for
all extension classes and decomposable endpoints.

Necessity follows from the explicit arrow and overlap exact sequences and
summand closure. Starting from any initial support, repeatedly adjoin all
valid arrow-join middles and both valid overlap middles. Since Ω is finite,
this process stabilizes. Its fixed point is extension- and summand-closed by
what we have proved. Every extension- and summand-closed category containing
the initial support contains every intermediate support, by necessity. The
fixed point is therefore exactly the desired closure.

## Covering-free dependency account

- Sections 2–4 prove the needed graph-map and rank-additive overlap facts from
  coefficient paths and linear equations. In particular they do not use
  Crawley-Boevey's covering-based general zero-relation Hom-basis proof.
- Section 1 uses direct Butler–Ringel string classification and canonical AR
  formulas, finite functor-defect decomposition, and rational separation.
  Their all-field scope and direct-source locators are recorded in the linked
  simplicity and mesh notes. For a string the division residue of its
  endomorphism ring is k: the graph-map basis has only its identity as a
  full-rank map, and all other basis maps lie in the radical. Thus the ordinary
  k-Hom dimensions have the normalized mesh convention here.
- The algebraic finite-type Artin Hom-order theorem has its full proof in the
  general mesh-weight note. Section 5 gives the required lifting version of
  the Fitting argument directly; no geometric cancellation theorem or equality
  between degeneration and extension orders is assumed.
- Section 7 uses the already proved occurrence-level cut-minimization lemma.
  It does not invoke the older covering-based local closure theorem, its
  elementary K0 consequences, or simple-family recognition.
- No quiver covering, permutation lifting, unwrapping of a cycle, or supporting
  covering-dependent recognition theorem occurs. The matching graphs record
  pairs of coefficient positions for linear equations; they are not covers
  of Q and no module is lifted to a covering algebra.
- No computation is evidence for this proof. Scratch Hom-support probes were
  route diagnostics only. All-field scope follows from the coefficient
  argument and the algebraic inputs; no specialization or generic-parameter
  assumption is used.

## Canonical implications

This supplies a full-scope covering-free proof of claim 13 at proved/agent,
including necessity and closure iteration. The earlier covering proof remains
historical evidence; it is not a premise of the replacement. The intermediate
simple-endpoint, numerical and rectangle notes remain valid at their recorded
scopes but are not substitutes for, or additional obligations of, this theorem.
No manuscript edit or independent mathematical audit is implied.

No `data/` files were produced.
