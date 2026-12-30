# Matching components by cycle indices and midpoints

Date: 2026-09-10T19:43:37+09:00
Agent: GPT-6
Status: proved/agent

## Result and conventions

Let D be a finite quiver whose underlying unoriented multigraph is a cycle
on r>=2 vertices. Write its vertices d_i and its edges e_i, with e_i joining
d_i to d_(i+1), all indices modulo r. The arrows may point either way.
For r=2, e_0 and e_1 are the two distinct parallel edges, not one edge used
twice. Let p:D -> Q be a quiver morphism injective separately on arrows
starting at each vertex and on arrows ending at each vertex.

The matching quiver H has vertices (j,i) with p(j)=p(i), and an arrow
(alpha,beta) for every pair of D-arrows with p(alpha)=p(beta), going from
(s(alpha),s(beta)) to (t(alpha),t(beta)). Its diagonal Delta consists of
vertices (i,i) and arrows (alpha,alpha).

Then:

1. Delta is a connected component. Both coordinate projections of every
   component are injective on vertices.
2. Every component is a path or a cycle. Every path component has at most
   r-1 vertices; every cycle component projects isomorphically to D in
   both coordinates.
3. If the two projections of a non-diagonal component traverse D in
   opposite cyclic directions, their vertex images are disjoint. In
   particular such a component is a path with at most floor(r/2) vertices.
4. Every cycle component traverses D in the same direction in both
   coordinates and is given by a cyclic shift preserving all signed labels.
   If the signed cyclic word of p is primitive, Delta is the only cycle
   component.

The new point in the proof is (3). An overlap of two oppositely traversed
arcs forces a diagonal midpoint vertex or a middle edge matched to itself
backwards. This removes the analysis of symmetries and reflections of a
cycle from the earlier proof, and gives the stronger floor(r/2) bound in
this case. No primitivity is needed for (1)--(3).

## 1. Coordinate description of a matching component

At (j,i), an arrow of H projecting to a given arrow incident with i must
pair it with an arrow at j of the same label and the same incidence
(starting or ending). The hypothesis on p allows at most one such arrow.
Thus either projection sends distinct incident edges to distinct edges.
Every H-vertex has degree at most two, and its components are finite paths
or cycles. No arrow incident with a diagonal vertex is non-diagonal, so
Delta is a whole component and is a copy of D.

Take a walk in H without immediate reversal. Its projections have no
immediate reversal either. On a cycle, after the first edge, continuation
without reversal must use the other incident edge. Thus a projected walk
continues in its initial cyclic direction. Choose the direction along the
H-walk so the second projection travels positively. Its vertices have the
form

    (j_t,i_t) = (d_(a+epsilon*t), d_(b+t)),    epsilon in {1,-1}.

If epsilon=1, the edge at step t projects to e_(a+t) and e_(b+t).
If epsilon=-1, it projects to e_(a-t-1) and e_(b+t), with opposite
cyclic traversals. These edge formulas matter for r=2: there the vertex
formulas alone do not distinguish the two traversal directions.

For 0<=t<u<r, neither coordinate at t equals its coordinate at u,
since 0<u-t<r. After r steps both coordinates return to their starting
positions, so the pair returns to the same H-vertex. Therefore a path
component has at most r vertices, and a cycle component has exactly r
vertices. Both projections are vertex-injective on every component; on a
cycle they are graph isomorphisms. We next improve the path bound and
exclude cycles traversed in opposite directions.

## 2. Opposite directions force disjoint vertex images

Let C be a component other than Delta, with opposite projection directions.
Use the formula

    j_t=d_(a-t),    i_t=d_(b+t)

for its vertices: t=0,...,L for a path and t=0,...,r-1 for a cycle.
Suppose the two vertex images meet. Then j_u=i_v for some u,v in this
range, so

    a-b = u+v  modulo r.

For every integer t between u and v, this gives

    j_t = i_(u+v-t).

If u+v is even, t=(u+v)/2 belongs to the interval and j_t=i_t. The
component meets Delta, which is impossible for C!=Delta.

If u+v is odd, put t=(u+v-1)/2. Both t and t+1 belong to the interval,
and the H-edge between them has coordinate edges

    e_(a-t-1) = e_(b+t),    e_(b+t).

Thus it pairs the same underlying D-edge with itself, but in opposite
traversal directions. This is impossible: pairing a D-arrow alpha with
itself gives the diagonal H-arrow (alpha,alpha), whose two coordinates
are traversed in the same direction. Equivalently, a directed edge cannot
be matched to itself with its endpoints interchanged. The edge-index
equality makes this argument valid for the two-edge cycle as well.

Hence the two vertex images of C are disjoint. Since each projection is
injective, 2|C_0|<=r. In particular C cannot be a cycle, and its number of
vertices is at most floor(r/2). An isolated non-diagonal vertex has
one-element disjoint images and obeys the same bound without any choice of
traversal direction.

## 3. A same-direction path cannot have r vertices

For positive traversal of D, let ell_i be the signed label of e_i:
p(e_i) if e_i points from d_i to d_(i+1), and p(e_i)^(-1) otherwise.
For a same-direction matching component, put h=a-b. The coordinate pairs
are (d_(i+h),d_i), and each matched edge gives

    ell_(i+h) = ell_i.

Suppose a path component has r vertices. Its second projection uses all
vertices and all edges except one, say e_j. Thus these equalities hold for
all i except j. The lists (ell_(i+h)) and (ell_i), indexed by all i modulo
r, have the same multiset of entries because translation by h permutes the
indices. Cancel the r-1 known equalities. The remaining equality is
ell_(j+h)=ell_j.

This equality gives an arrow of H pairing the two omitted edges. Equality
of signed labels says both that their Q-arrow labels agree and that their
orientations agree relative to the positive traversal. Its endpoints are

    (d_(j+h),d_j),    (d_(j+h+1),d_(j+1)),

in one order or the other. These are exactly the two endpoints of the
supposed path component. The missing arrow therefore closes the path into
a cycle, a contradiction. So every same-direction path has at most r-1
vertices. Together with Section 2 this proves the path bound without a
classification of cycle symmetries.

## 4. Primitivity excludes the remaining cycles

By Section 2, a cycle component has the same direction in both projections.
It gives ell_(i+h)=ell_i for every i. If h=0, it is Delta. Otherwise take
0<h<r and put d=gcd(r,h). The shifts by h generate the same subgroup of
Z/rZ as the shift by d, so ell_(i+d)=ell_i for every i. Thus the word

    w = ell_0 ... ell_(r-1)

is the (r/d)th power of v=ell_0 ... ell_(d-1).
The segment v is closed in Q: the initial Q-vertices of the equal signed
letters ell_d and ell_0 are p(d_d) and p(d_0), so p(d_d)=p(d_0).
Consequently, if w is primitive as a closed walk, h!=0 is impossible.
Only Delta remains as a cycle component.

The local injectivity hypothesis on p also makes w cyclically reduced:
consecutive inverse labels would require two arrows of the same label both
starting, or both ending, at one D-vertex. This applies at the cyclic join
as well. For the primitive closed walks in the large-module construction,
these hypotheses are therefore exactly the existing ones.

## 5. Consequence for cycle bricks

Let X be a representation of D with X(i) nonzero at every vertex and
End_D(X)=k. Assume the signed word of p is primitive. Form M=p_*X by
summing vertex spaces over p-fibres, and put m=max_q |p^(-1)(q)|.
Then

    End_Q(M)/rad End_Q(M) = k,    (rad End_Q(M))^m = 0,
    dim_k M = dim_k X.

For completeness, the algebraic argument is as follows. Write an
endomorphism of M in blocks f_(j,i). For a Q-arrow c:q -> q', with
i over q and j over q', the corresponding block equation is

    f_(j,t(beta)) X(beta) = X(alpha) f_(s(alpha),i),

where beta is the unique arrow labelled c starting at i, and alpha the
unique arrow labelled c ending at j; an absent term is zero. When both
terms occur, their f-blocks are joined by (alpha,beta) in H. Thus retaining
the blocks of a single component C gives another endomorphism. Write E_C
for the resulting subspace. Then

    E=End_Q(M) = direct-sum_C E_C,    E_Delta=k id_M.

Each component projection is injective, so every element of E_C has at most
one potentially nonzero block in each row and column. For C!=Delta it also
has a zero block column, because C has at most r-1 vertices. Products of
these matrices still have at most one block per row and column.

A product f_l ... f_1 of elements from non-diagonal component spaces cannot
have a nonzero diagonal block. If it did, its diagonal part would be a
nonzero scalar identity, since E_Delta=k id_M. All vertex spaces are
nonzero, so the diagonal would occupy every row and column. The product
would then have no other blocks and would equal this scalar identity.
But the zero column of f_1 remains zero in the product, a contradiction.

Let N be the sum of the E_C for C!=Delta. The argument for two factors
shows N^2 contained in N, so E=k id_M plus N makes N an ideal with E/N=k.
If a product of m component elements from N had a nonzero block, the unique
chain of block indices would contain m+1 vertices of one fibre. An index
would repeat; the intervening product would have a nonzero diagonal block,
contrary to the preceding paragraph. Hence N^m=0, and N is the Jacobson
radical. Summing over fibres preserves total vector-space dimension.

## Evidence and canonical implications

This is an agent proof, not owner-checked, and no novelty is asserted. The
checks are algebraic: both projection directions, equal indices, the
midpoint edge, the two distinct edges when r=2, the missing-edge closure,
and the closed primitive root are all treated above. No finite computation
or new literature input is used.

The note replaces the cycle-symmetry argument in
[the primitive-band note](2026-09-09-151923-primitive-band-proof-by-zero-columns.md)
and strengthens its path bound for opposite traversal directions. It gives
an alternative primitive-band proof for Claim 1. For the nonprimitive
version in Claim 2, every path component still omits a vertex, and every
cycle component is still a label-preserving shift. The remaining argument
excluding isomorphisms between X and its shifted copies is unchanged from
[the general winding proof](2026-09-09-150039-direct-band-winding-without-coverings.md).
The statements of Claims 1 and 2 are unchanged. No manuscript or writing
state is edited.
