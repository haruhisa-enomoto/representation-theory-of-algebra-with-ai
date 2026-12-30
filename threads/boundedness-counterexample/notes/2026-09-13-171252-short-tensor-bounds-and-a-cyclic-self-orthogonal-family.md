# Short tensor bounds and a cyclic self-orthogonal family

Date: 2026-09-13T17:12:52+09:00
Last checked: 2026-09-13T17:26:21+09:00
Agent: /root
Status: proved/agent, with the finite graph ingredients verified-computationally

## Results and scope

For the fourteen-module `a31` and thirty-module `d5` hereditary pools
in the [source note](2026-09-13-164911-hereditary-hom-cycles-and-inner-gradings.md)
and its [computation record](../../../results/boundedness-counterexample/hereditary-hom-cycles.md),
over GF(2), every basic presilting family of shifted length-t tensor
words satisfies Boundedness for t=1,2,3. The bounds are respectively
4^t and 6^t. All integer relative shifts are allowed.

This does not extend to a proof that compatible tensor words always
have an acyclic endomorphism quiver. Over every field, sixfold products
of the six regular `a31` modules give a self-orthogonal direct sum of
eight bricks whose endomorphism algebra is the radical-square-zero
oriented eight-cycle. Its Cartan matrix has rank seven, while the
eight module classes span a primitive rank-eight subgroup.
More generally, every self-orthogonal directed eight-cycle of tensor
words in these six regular modules has independent classes, in every
tensor length and over every field. This last assertion has a finite
computer-assisted proof, given below.

The latter example is not a Boundedness counterexample. Its ambient
algebra has 4096 simples. Its purpose is to exclude directedness and
Euler-matrix nonsingularity as unrestricted proof assumptions for
external-product families. No publication-novelty claim is made.

## Why small tensor powers have no Hom cycles

For a family of exceptional modules over a hereditary algebra, form
the directed graph G with an edge i→j, i≠j, when

    Hom(M_i,M_j)≠0 and Ext¹(M_i,M_j)=0.

Suppose tensor words U=⊗ M_(i_a) and V=⊗ M_(j_a) belong to a
self-orthogonal family and Hom(U,V)≠0. Every coordinate Hom is
nonzero. Graded Künneth and the vanishing of Ext¹(U,V) then force
Ext¹(M_(i_a),M_(j_a))=0 in every coordinate. Thus a nonidentity
coordinate of this Hom arrow is an edge of G.

For each of the two recorded pools, G has exactly one nontrivial
strongly connected component. In the common labeling

    A, B, C, D=Y_AB, E=Y_BC, F=Y_CA,

it is the directed six-cycle

    A→F→C→E→B→D→A.                                  (1)

All other strongly connected components are singletons. The six
objects in the two algebras have identical Hom and Ext¹ tables over
GF(2). These assertions are checked directly against the preserved
QPA profiles by the
[finite-ingredient verifier](../../../experiments/boundedness-counterexample/hereditary-tensor-cycle-bound.py).

Consider a directed cycle of nonzero Hom maps between distinct words
in a compatible family. Projecting onto any coordinate gives a closed
walk in G. That coordinate is either constant or stays in (1), taking
zero or one forward step at each edge. Remove the constant coordinates.
The projected words remain distinct and compatible, with at most t
active coordinates. Any nonconstant closed walk has at least six
edges, so the original Hom cycle has length at least six.

The complete compatibility graphs on the six regular letters have
clique number at most four for tensor length two, and at most eight
for length three. These are exact decisions on 36 and 216 vertices,
excluding targets five and nine. For the one-factor case the bound
two follows as well: a compatible three-letter family would yield
nine compatible length-two words, contradicting the bound four.
Consequently:

- in a tensor square, a Hom cycle would contain at least six words
  inside a compatible family of at most four, which is impossible;
- in a tensor cube, a shortest Hom cycle could only have length 6,7,8.

The remaining three short-cycle decisions are finite and small. In
length ℓ∈{6,7,8}, each nonconstant coordinate must make exactly six
forward steps; it cannot wind twice. Its schedule is therefore a
six-element subset of the ℓ edge positions. Simultaneous rotation by
two places in (1) preserves the entire Hom/Ext table, so its starting
phase can be normalized to zero or one. There are exactly
2 binomial(ℓ,6) coordinate patterns: 2,14,56 respectively.

Select at most three patterns. Require distinct rows and, for each
ordered row pair, either a coordinate with zero total Hom or no
coordinate with positive Ext. These are exactly the Künneth
compatibility conditions. Repeated identical patterns can be removed:
they change neither a zero/nonzero support condition nor distinctness
of rows. The resulting Boolean decisions are UNSAT for all three
lengths. The verifier records their full construction and outcomes.
Thus no Hom cycle occurs in a compatible tensor cube either.

The two small clique decisions were rerun when promoted to load-bearing
ingredients of this all-shifts argument; the larger stopped searches
were not rerun. This finite certificate has exactly the stated source
scope, not arbitrary hereditary modules.

## Arbitrary shifts and the rank bound

Let U[s] and V[u] be shifted tensor words, where U,V are modules.
Their unshifted graded Hom has no negative cohomological degree. If
s>u, every nonzero unshifted Hom group becomes a positive Hom group
from U[s] to V[u]. Presilting compatibility therefore forces total
Hom in this direction to vanish.

Order a presilting family by increasing shift. Its Euler matrix is
block upper triangular. Within a fixed shift, positive Ext vanishes
and negative Hom is absent, so that block is precisely the ordinary
Hom-dimension matrix. The preceding argument says its nonidentity
Hom graph is acyclic for t≤3. Order each block topologically. The full
Euler matrix is then upper triangular with diagonal one.

The Euler pairing factors through K_0 of the ambient tensor algebra,
of rank n^t. The invertible family matrix consequently has at most
n^t rows. This proves the announced all-shifts bounds over GF(2).

The full `d5` unshifted tensor-square search and the shifted `a31`
square search were stopped after this proof was checked. Their
termination is not an UNSAT solver result. Their mathematical scopes
are covered by the argument above, and so is the previously unsearched
tensor-cube scope.

## Eight self-orthogonal modules with a cyclic endomorphism algebra

Let H be the path algebra of 0→1→2→3 together with 0→3, over an
arbitrary field. Use the six thin modules with all supported arrows
one and dimension vectors

    A=(0,1,0,0), B=(0,0,1,0), C=(1,0,0,1),
    D=(0,1,1,0), E=(1,0,1,1), F=(1,1,0,1).

Over H^⊗6 take the following ordered tensor words:

    T0 = A F A F A A
    T1 = F C F C A A
    T2 = C E C E F F
    T3 = E B C E C F
    T4 = B D E E E C
    T5 = D D B B B E
    T6 = A D B D D B
    T7 = A A D A A D.

Spaces separate tensor factors. The
[fixed-candidate verifier](../../../experiments/boundedness-counterexample/self-orthogonal-eight-cycle.py)
computes the six source Hom and Ext¹ tables with QPA and multiplies
their degree-zero/degree-one polynomials. For every i,j it obtains

    Ext^p(T_i,T_j)=0 for every p>0,
    dim Hom(T_i,T_j)=1 if j=i or j=i+1 mod 8,
                       0 otherwise.                  (2)

All degrees beyond six vanish by the hereditary projective-dimension
bound in each factor. Thus T=⊕ T_i is self-orthogonal and has pd at
most six. Each End(T_i)=k, so the summands are indecomposable. The
class calculation below also proves they are pairwise nonisomorphic.

This verification extends to every field for a concrete reason.
The source modules are thin, and their arrow matrices are zero or
one. All equations for a Hom map are equalities of scalar variables
or forced zeros. Their ranks are characteristic-independent. The
hereditary Euler formula then gives the same Ext¹ dimensions over
every field. Künneth consequently proves (2) over every field, not
only over the GF(2) used for the source computation.

Choose a nonzero map on each successive edge in (2). Every composite
of two such maps is zero, since its target Hom space is zero.
Together with the eight scalar identities these maps form a basis
of End(T). Hence

    End(T) ≅ k(oriented 8-cycle)/(all paths of length two).

This is a sixteen-dimensional self-injective Nakayama algebra. Its
Cartan matrix is I+P, with P the cyclic permutation matrix. Over Q
it has rank seven, with alternating null vector (1,−1,...,1,−1).

## The class relation is absent

In the primitive lattice spanned by [A],[B],[C], the six source
vectors are

    (1,0,0), (0,1,0), (0,0,1),
    (1,1,0), (0,1,1), (1,0,1).

For the eight tensor vectors, take the eight coefficient coordinates

    000000, 000001, 001001, 001111,
    020200, 101112, 112120, 212100,

where 0,1,2 index [A],[B],[C]. Their 8×8 minor, in the displayed
word order, has determinant one. The verifier includes the full minor.
Thus these eight classes are independent and span a primitive
sublattice, even though their Euler matrix has rank seven.

The dimensions of the eight modules are

    9,36,324,108,108,12,8,4,

so dim T=609. The ambient algebra has dimension 11^6=1,771,561 and
4^6=4096 simples. In particular, this is neither a Boundedness
counterexample nor a counterexample to independence of module classes.

## Every regular eight-cycle has independent classes

The preceding independence is not an accident of the displayed words.
Let T_0,...,T_7 be distinct tensor words in the six thin modules over H,
with nonzero Hom(T_i,T_(i+1)) cyclically, and suppose their direct sum
is self-orthogonal. Their classes are linearly independent over Q,
regardless of the number of tensor factors or the coefficient field.

First, any directed cycle on distinct compatible words has length at
least eight. Length below six is excluded by projection to (1). In
length six, each active coordinate advances at every step. For two
rows two steps apart, the reverse advance is four in every active
coordinate. In length seven, each active coordinate pauses once. For
two rows three steps apart, the reverse advance is three or four in
every active coordinate. The source Ext table has nonzero Ext¹ for
every advance of three or four. In either case Künneth gives nonzero
positive Ext, a contradiction. Constant coordinates have nonzero Hom
and cannot kill it. This argument has no tensor-length bound.

Consequently every eight-cycle is induced: a nonconsecutive Hom arrow
would complete a shorter directed cycle. Its Hom matrix is I+P_8,
and the sole possible class relation is alternating, since every
class relation lies in the left kernel of this Euler matrix. We do
not assume that this necessary relation actually holds.

Each active coordinate of an eight-cycle advances six times and
pauses twice. The simultaneous two-step rotation of (1) is a
permutation of the three basis classes [A],[B],[C], preserving both
the Hom/Ext tables and class rank. Normalize each starting phase to
zero or one. There are only 2 binomial(8,6)=56 possible columns.
Remove constant columns and repeated columns. Compatibility and row
distinctness are unchanged. A dependent family remains dependent
under this removal: adding a nonzero tensor factor to each of a
linearly independent list preserves independence. To see the latter
over Q, choose a linear functional nonzero on all the finitely many
added vectors and contract that factor. The resulting vectors are
nonzero scalar multiples of the original independent list.

It therefore suffices to exclude dependent compatible eight-row
families made from subsets of the 56 columns. The
[rank-cut verifier](../../../experiments/boundedness-counterexample/eight-cycle-class-independence.py)
does this without constructing vectors of dimension 3^56:

1. Boolean variables select columns. For each pair, impose row
   distinctness and the exact two directed Künneth vanishing conditions.
2. A subset of columns whose eight tensor vectors have rank eight
   cannot occur inside a dependent family. Exclude every superset
   of that subset with one Boolean clause.
3. The preserved certificate contains 201 such subsets, each of size
   two or three. For each, the verifier constructs the explicit 8×9
   or 8×27 tensor coefficient matrix over Q and checks rank eight.
4. The Boolean compatibility problem with these clauses is UNSAT.

The discovery used Gram matrices, whereas the verifier checks the
explicit tensor vectors. Thus the rank checks do not depend on the
Gram-matrix construction. The final Boolean decision uses Z3 in both
cases; no independent SAT-proof checker is claimed. The source tables
are field-independent for the thin-module reason proved above. This
establishes the announced all-field, all-tensor-length eight-cycle
independence theorem, with precisely the stated computer assistance.

The alternative full 56-column integer Gram-norm search was stopped
after this certificate passed. Its interruption is not an UNSAT
result; its mathematical target is covered by the new certificate.

## Canonical implications

The two hereditary source pools are closed through tensor length three,
with arbitrary shifts, over GF(2). The later
[internal-degree proof](2026-09-13-173256-internal-hom-degree-bounds-all-hereditary-tensor-powers.md)
closes a31 in all tensor powers and shifts over every field. Longer
powers of d5 remain unexcluded.
The explicit sixfold example shows that a blanket proof by ordering
Hom maps, or by declaring the Euler matrix nonsingular, cannot cover
all compatible external-product families. The universal goal remains
unresolved. The gap between a singular Euler pairing and dependent
module classes is real in this example and must not be suppressed.
In this six-module source, no directed eight-cycle in any tensor
power supplies dependent classes. Longer cycles and larger compatible
families are not excluded by that theorem.
