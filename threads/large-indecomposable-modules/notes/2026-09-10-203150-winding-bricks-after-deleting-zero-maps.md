# Winding bricks after deleting zero maps

Date: 2026-09-10T20:31:50+09:00
Agent: GPT-6
Status: proved/agent

## Statement

Let k be any field, and let D be a finite quiver whose underlying
unoriented multigraph is a path (a single vertex is allowed) or a cycle
on at least two vertices. Let p:D -> Q be a morphism to a finite quiver,
injective separately on incoming and outgoing arrows at each vertex.
Let X be a possibly infinite-dimensional representation with End_D(X)=k.
Zero vertex spaces and zero arrow maps are allowed. Assume

    X isomorphic to sigma^*X implies sigma=id

for every quiver automorphism sigma of D with p sigma=p, where
(sigma^*X)(i)=X(sigma(i)). Write S={i:X(i)!=0}, form p_*X by the usual
fibre sums and arrow blocks, and put

    m=max_q |S intersect p^(-1)(q)|.

Then

    End_Q(p_*X)/rad End_Q(p_*X)=k,
    (rad End_Q(p_*X))^m=0,
    dim_k(p_*X)=dim_k X.

In particular p_*X is indecomposable. The symmetry assumption is automatic
if D is a path, or if X has a zero vertex space or zero arrow map.

The proof removes the nonzero-arrow restriction of the previous
component-unit argument. It also extends Claim 2 to path quivers and
removes its requirement that all vertex spaces be nonzero. The sharp
geometric path bound and primitive-word arguments are not needed.

## 1. One return argument replaces the factorial power

Let I be a finite nonempty set partitioned into fibres I_a, with nonzero
vector spaces V_i, and put m=max_a |I_a|. Let E be a unital k-subalgebra
of End_k(direct-sum_i V_i), preserving the fibre sums, such that every
f in E has diagonal blocks lambda(f) id_(V_i) for one common scalar.

Call a matrix sparse here if it has at most one nonzero block in each row
and column. If a sparse b in E satisfies b^m != 0, a nonzero block of b^m
has a unique chain of m+1 block indices in one fibre. Some index repeats.
The intervening power b^d, for 1<=d<=m, has a nonzero diagonal block:
the intervening composition is a factor of a nonzero composition, and the
chain is unique. Its diagonal is therefore a nonzero scalar identity.
Since b^d is sparse, its diagonal occupies all rows and columns, so

    b^d=lambda id,    lambda!=0.

Thus b is invertible. We have proved the sharper dichotomy

    b is invertible, or b^m=0.                         (1)

No classification of the partial permutation into paths and cycles, or
choice of a common multiple of cycle lengths, is needed.

Suppose now that N={f:lambda(f)=0} is spanned by sparse noninvertible
elements. Each spanning element has mth power zero by (1). A product of
such elements cannot have a nonzero diagonal block: sparsity would make
the product a nonzero scalar identity, giving its first factor a left
inverse, impossible for a nilpotent map on a nonzero vector space.
It follows that N^2 is contained in N, so E=k id direct-sum N makes N an
ideal with quotient k. A nonzero block of a product of m spanning elements
would again repeat an index and give a nonzero diagonal block in a
consecutive subproduct. This is impossible. Hence N^m=0 and N=rad E.

All these arguments count blocks. They apply to arbitrary-dimensional
V_i and include m=1.

## 2. Discard the zero data

Let D_X be the quiver with vertex set S and with exactly those arrows
alpha of D for which X(alpha)!=0. Both endpoints of such an arrow lie
in S. Write X_X for the restriction of X to D_X. Deleting the other
vertices and arrows changes neither its endomorphism algebra nor its
push-down:

    End_(D_X)(X_X)=End_D(X)=k,
    (p|_(D_X))_*X_X=p_*X.

The first equality holds because a zero arrow imposes only the equation
0=0, and a zero vertex space contributes a unique zero component.
The second holds because every deleted arrow block and vertex summand
was zero.

The quiver D_X is connected. Otherwise its nonempty connected components
would split X into nonzero summands, producing a nontrivial idempotent
endomorphism. As a connected subgraph of a path or cycle, D_X is a path
or the whole cycle. Every vertex space and arrow map of X_X is nonzero.

## 3. A labelled path has no nonidentity symmetry

For a connected quiver with a locally injective map to Q, a label-preserving
automorphism fixing a vertex is the identity. Local injectivity fixes each
incoming and outgoing arrow at that vertex, then their other endpoints;
connectedness propagates this to the entire quiver.

A label-preserving automorphism of a finite path preserves its centre, which is a vertex
or an edge. If it is a vertex, that vertex is fixed. If it is an edge,
the source and target of that directed edge are fixed individually. In
either case there is a fixed vertex. Thus the automorphism is the identity.
The single-vertex path is included.

In particular the restricted map D_X -> Q has no nonidentity symmetry
when D_X is a path. If an ambient automorphism sigma of D preserves X
up to isomorphism, it preserves D_X. In the path case it therefore fixes
every vertex of D_X, and the preceding propagation in D forces sigma=id.
This proves the automatic-stabilizer assertion in the statement.

## 4. Matching components need only injective projections

Write H for the matching quiver of D_X -> Q: its vertices are pairs
(j,i) with p(j)=p(i), and its arrows pair equally labelled arrows, with
paired sources and targets. Local injectivity makes both projections
injective on incident edges. Components have degree at most two.

Both projections of every component are vertex-injective. For a path
D_X, a walk without immediate reversal traverses a subpath and never
repeats a vertex. For a cycle on r vertices, each projected walk continues
around the cycle after its first edge, and the pair of coordinates first
returns after r steps. A path component therefore has at most r vertices,
and a cycle component has exactly r vertices. The two parallel edges for
r=2 are treated as distinct edges. No sharper path bound is required.

The diagonal pairs form a whole component Delta. For M=p_*X, retaining
the blocks of one component preserves endomorphism equations: each arrow
equation has at most one term on either side, and when both occur their
endomorphism blocks are joined by a matching arrow. We obtain

    End_Q(M)=direct-sum_C E_C,    E_Delta=End_(D_X)(X_X)=k.

Injectivity of both projections makes each element of E_C sparse. The
diagonal part of every endomorphism is a common scalar.

## 5. Exclude invertible off-diagonal components

An invertible F in E_C must have a bijective block-position map
sigma:S -> S and isomorphisms F_i:X(i) -> X(sigma(i)). For any arrow
beta:i -> j of D_X, the equation at the block from X(i) to X(sigma(j))
has nonzero left side F_j X(beta). Its right side must therefore contain
an arrow alpha:sigma(i) -> sigma(j) with the same label as beta, and

    F_j X(beta)=X(alpha)F_i.

Uniqueness by label makes this assignment injective on arrows, hence
bijective by finiteness. Thus sigma is a label-preserving automorphism of
D_X, and the F_i give X_X isomorphic to sigma^*X_X.

If D_X is a path, Section 3 forces sigma=id. If D_X is a cycle, it is
all of D and the assumed isomorphism stabilizer forces sigma=id.
Either way F has only diagonal blocks, so C=Delta. Therefore every
off-diagonal component consists of noninvertible sparse endomorphisms.
Section 1 applies and gives the stated field quotient and radical bound m.
Taking direct sums over fibres preserves total dimension.

## Canonical implications

This is an agent proof, not owner-checked. It strengthens Claim 2 by allowing
paths, zero vertex spaces and zero arrow maps, with the exponent counting
only nonzero vertex spaces in each fibre. The previous cycle theorem is
contained in this statement, so it is replaced in the catalog rather than
retained as a separate weaker claim.

For Claim 1, the construction and final bounds are unchanged. The common
matrix lemma is shorter, and the winding theorem no longer needs a
separate geometric proof to handle zero arrows. The earlier midpoint
and sharp path-count results remain valid independent geometric facts,
but no longer carry part of the current winding proof.

This note supplements the
[component-unit argument](2026-09-10-201818-component-units-replace-primitive-word-geometry.md).
Its scalar-power dichotomy remains valid; Section 1 gives the sharper
power m directly by the same return-of-an-index argument used for the
radical bound. The covering application in that note uses the new lemma
without any change to its hypotheses or construction.

No computation, new literature input, manuscript edit or writing-state
change is made.
