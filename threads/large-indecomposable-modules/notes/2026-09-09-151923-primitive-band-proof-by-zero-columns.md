# Primitive bands and missing block columns

Date: 2026-09-09T15:19:23+09:00
Agent: GPT-6
Status: proved/agent

## Result

Let k be any field. Let D be a finite quiver whose underlying unoriented
multigraph is a cycle with r >= 2 vertices; two parallel edges are allowed.
Let p:D -> Q be a morphism to a finite quiver, injective separately on the
incoming and outgoing arrows at every vertex. Such a morphism will be
called a winding. Choose a direction of traversal of D. Reading each
arrow label p(e) with sign +1 or -1 according to that traversal gives a
cyclically reduced closed word w in Q. Assume w is primitive, meaning it
is not a proper power of a shorter closed word.

Let X be a representation of D such that X(i) is nonzero at every vertex
and End_D(X)=k. No condition on individual arrow maps is imposed. Put
M(q)=direct-sum_{p(i)=q} X(i), with each Q-arrow acting by the corresponding
blocks X(e), and put m=max_q |p^{-1}(q)|. Then

    End_Q(M)/J(End_Q(M)) ~= k,    J(End_Q(M))^m=0.

In particular M is indecomposable. All vector spaces may have arbitrary
dimension, and dim_k M=dim_k X.

The simplification is that every off-diagonal component of an endomorphism
has a zero block column. Products of such components cannot become nonzero
scalar identities. A repeated position in a sufficiently long product would
force exactly that impossible conclusion.

## 1. Matching positions on a cycle

Define a finite quiver H as follows. Its vertices are pairs (j,i) of D-vertices
with p(j)=p(i). Its arrows are pairs (d,e) of D-arrows with p(d)=p(e),
with the paired sources and targets. The first coordinate is the target
block index and the second coordinate is the source block index.
Both projections H -> D are locally injective on incoming and outgoing
arrows. Every vertex of the underlying multigraph of H therefore has
degree at most two. Its connected components are paths (including isolated
vertices) or cycles.

Each coordinate projection is injective on the vertices of a component.
Indeed, a walk with no immediate reversal in H projects to walks with no
immediate reversal in D. Each projection consequently moves in one fixed
direction around the r-cycle. After r steps both coordinates return to
their starting positions, and neither coordinate can repeat earlier.
Thus a path component has at most r vertices, and a cycle component has
exactly r vertices and maps isomorphically onto D by both projections.

The diagonal pairs (i,i) form a whole connected component Delta: local
injectivity of p makes every arrow incident with a diagonal pair diagonal.

We strengthen the bound for path components.

**Lemma. Every path component of H has at most r-1 vertices.**

Suppose that C is a path component with r vertices. Its two coordinate
projections identify it with two spanning paths in D, each obtained by
deleting one edge. Their matching extends uniquely to a symmetry sigma
of the underlying cycle, by matching the deleted edges as well. For every
vertex i, the pair (sigma(i),i) belongs to C. On all but one edge, sigma
preserves arrow direction and label.

If sigma fixes a vertex, C contains a diagonal pair and hence is Delta,
which is a cycle, a contradiction. If sigma reverses the direction around
the cycle and has no fixed vertex, r is even and sigma fixes two edges
setwise while interchanging the endpoints of each. At least one of these
two edges belongs to the spanning path. That edge cannot be matched to
itself as a quiver arrow with its endpoints interchanged. Thus sigma
cannot reverse the direction around the cycle.

It remains that sigma is a cyclic shift. Let l_e denote the signed arrow
label of e when D is traversed in the chosen direction. On all but the
deleted edge, l_{sigma(e)}=l_e. Since sigma permutes the complete edge set,
the multisets of labels (l_{sigma(e)}) and (l_e) coincide. Cancelling the
r-1 known equalities gives equality for the deleted edge too. Hence the
deleted edges also determine an arrow of H joining the endpoints of C.
This contradicts the assumption that C is a path component. The argument
includes the two-edge cycle, viewed as a multigraph. This proves the lemma.

The lemma does not require primitivity. Primitivity excludes the remaining
non-diagonal cycle components. Such a component gives a quiver automorphism
sigma of D over Q. A vertex fixed by sigma would put the component in
Delta. A reversal without a fixed vertex would reverse two edges and hence
could not be a quiver automorphism. Any nonidentity sigma is therefore a
nontrivial cyclic shift preserving the entire signed word. The word then
has a period d<r dividing r, so it is a proper power. Its period is itself
a closed walk because repetition of the first signed arrow also repeats
its initial Q-vertex. This contradicts primitivity.

Consequently, when w is primitive, Delta is the only cycle component of H,
and every other component omits a vertex in each coordinate projection.

## 2. Endomorphisms and zero columns

Write an endomorphism f of M in blocks f_{j,i}:X(i)->X(j). For a Q-arrow c,
the equation f M(c)=M(c) f at a block slot (j,i) is

    f_{j,t(e)} X(e) = X(d) f_{s(d),i},

where e is the unique D-arrow of label c starting at i, if there is one,
and d is the unique D-arrow of label c ending at j, if there is one.
An absent term is zero. If both terms are present, the two f-blocks are
joined by the H-arrow (d,e). If only one term is present, the equation
involves just that one block.

It follows that retaining only the blocks in any component C of H gives
another endomorphism. Write E_C for the space of these endomorphisms. Then

    E=End_Q(M)=direct-sum_C E_C,    E_Delta=End_D(X)=k id.

Thus the diagonal part of every endomorphism is scalar. The vertex
injectivity of the two projections of C also says that every element of
E_C has at most one potentially nonzero block in each row and each column.
Products of such block matrices retain this property. For C != Delta,
Section 1 supplies a zero block column in every element of E_C.

Suppose a product f_l ... f_1, with f_a in E_{C_a} and C_a != Delta,
has a nonzero diagonal block. Its diagonal part is lambda id for a
nonzero scalar lambda. Since every X(i) is nonzero, these diagonal blocks
occupy every row and column. The product has at most one nonzero block
in each row and column, so the whole product is lambda id. But f_1 has
a zero block column, which remains zero after multiplication on the left.
This is a contradiction.

Let N=direct-sum_{C!=Delta} E_C. The argument for two factors shows that
N^2 is contained in N. Since E=k id+N, the space N is a two-sided ideal
and E/N=k.

Now consider a product of m component endomorphisms from N. A nonzero
block would have a unique sequence of intermediate indices, since each
factor has at most one block in each row and column. These m+1 indices
all belong to one p-fibre, so some index repeats. The consecutive subproduct
between its two occurrences has a nonzero diagonal block, contrary to the
preceding paragraph. Thus every such product vanishes. The decomposition
into E_C has finitely many summands, so expansion gives N^m=0. A nilpotent
ideal with field quotient is the Jacobson radical; this proves the result.

## 3. Application to large modules

Let B=kQ/I be a finite-dimensional monomial algebra with a nonempty
cyclically reduced closed walk w such that no directed segment of a power
of w belongs to I. Replace w by its primitive root. This root is a closed
walk, remains cyclically reduced, and retains the condition on zero relations:
each directed segment of a power of the root occurs in a sufficiently large
power of w.

Form its cycle quiver D and winding p:D -> Q. The arrows of D have mixed
orientation, since an entirely directed cycle would have powers of
unbounded length outside I, contrary to finite dimensionality of B.
Thus D has a source u and at least two vertices.

For any infinite cardinal kappa choose a Kronecker representation
(V,W;a,b) with dim_k V=dim_k W=kappa and endomorphism algebra k.
Put V at u, W at every other vertex, a,b on the two arrows leaving u,
and identity maps on the remaining arrows. Deleting u leaves a connected
path of identity maps. Hence an endomorphism has one common map on all
W-spaces, and the remaining two equations are precisely the Kronecker
endomorphism equations. The resulting D-representation X has End_D(X)=k
and a nonzero space at every vertex.

Section 2 applies directly. The assembled Q-representation satisfies I:
a nonzero block in a path action follows a directed path in D, and its
image is a directed segment of a power of the primitive word. No path in
I can have such a block. Thus M is a B-module with

    dim_k M=kappa,    End_B(M)/J ~= k,    J^m=0,

where m is the largest vertex-fibre size of the primitive cycle. It is
fixed before kappa is chosen. Only the existence of the large Kronecker
brick is used; no injectivity or noninvertibility property of a or b is
needed in this band argument.

## 4. Relation to the general winding theorem

For a nonprimitive cycle, non-diagonal cycle components may exist.
Nevertheless the lemma in Section 1 still removes every path component
with r vertices. In the general proof, a nonzero scalar product therefore
forces its first factor to belong to a cycle component immediately.
The split-map argument for the resulting automorphism then applies exactly
as in Section 3 of the [earlier direct-winding note](2026-09-09-150039-direct-band-winding-without-coverings.md).

It follows that the general theorem recorded in Claim 2 only needs X(i)
nonzero at each vertex, in place of the stronger assumption that every
arrow map X(e) is nonzero. Its condition excluding isomorphisms under
nonidentity label-preserving automorphisms remains necessary to that proof.

The earlier note's statement that a path component "may have r vertices"
is corrected by Section 1. Its theorem and proof remain valid: the
missing-arrow argument treated an impossible case. The new result removes
that detour and weakens the hypotheses.

## Evidence and limits

This is an authoring-agent proof, checked algebraically for paths visiting
all vertices, both orientations of cycle symmetries, two parallel edges,
loops in Q, the primitive-root step, and the finite block-matrix expansions
with arbitrary-dimensional entries. No independent review, owner check,
or finite computation is claimed.

The only literature input to Section 3 is Goebel--Simson, "Rigid families
and endomorphism algebras of Kronecker modules," Israel Journal of
Mathematics 110 (1999), 293--315, Corollary 1.3, p. 296,
[DOI 10.1007/BF02808185](https://doi.org/10.1007/BF02808185), applied to k.
The existing GS99 source audit in [SOURCES](../SOURCES.md) checks the exact
infinite-cardinal statement. The finite combinatorial and endomorphism
arguments above are proved here; their publication novelty is not asserted.

The tame concealed case of the full algebraically closed theorem still uses
the original universal covering. This note concerns only the mathematics;
no manuscript or publication artifact is revised, and no data/ files are
produced.

## Canonical implications

- Claim 1 retains its statement and proved/agent status, with the shorter
  primitive-band proof as an alternative for its monomial case.
- Claim 2 is strengthened from nonzero arrow maps to nonzero vertex spaces.
- The earlier note's assertion about a full-vertex path component is corrected.
- The current manuscript remains unchanged under the owner's clarification
  that this is a pre-paper mathematics session.
