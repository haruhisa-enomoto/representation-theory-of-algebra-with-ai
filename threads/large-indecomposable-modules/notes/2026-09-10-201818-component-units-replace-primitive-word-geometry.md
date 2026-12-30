# Component units replace primitive-word geometry

Date: 2026-09-10T20:18:18+09:00
Agent: GPT-6
Status: proved/agent

## Result and scope

The finite-block argument can be strengthened by replacing the zero-column
hypothesis with noninvertibility of the component endomorphisms. The reason
is elementary: if every diagonal block of every endomorphism is a common
scalar, an endomorphism having at most one nonzero block in each row and
column is either nilpotent or invertible.

This has two consequences for the large-indecomposable proof.

1. In the band construction, invertible components would be symmetries
   preserving a marked Kronecker source. This is impossible off the
   diagonal. The proof needs neither a primitive word nor the midpoint,
   reflection, missing-edge or spanning-path arguments.
2. For a Galois covering, the sharper bound by the largest support fibre
   holds under the original hypothesis that the brick is not isomorphic
   to any nonidentity translate. Trivial setwise support stabilizer is
   no longer necessary.

All vector spaces may be infinite-dimensional. The finite quantities used
below count blocks, not vectors. No finite-dimensional Fitting argument is
used. No new literature result or novelty assertion enters the proof.

## 1. A partial-permutation endomorphism is nilpotent or invertible

Let I be a finite nonempty set partitioned into fibres I_a, let every V_i
be a nonzero k-vector space, and put V=direct-sum_i V_i. Let E be a unital
k-subalgebra of End_k(V) whose elements preserve the fibre sums. Suppose
that every f in E has diagonal blocks

    f_(i,i) = lambda(f) id_(V_i)

for a common scalar lambda(f). Set m=max_a |I_a|.

Suppose b in E has at most one nonzero block per row and column. Its
nonzero block positions give a partial permutation of I preserving each
fibre. The directed graph of this partial permutation consists of disjoint
paths and cycles. A path has fewer than m edges and a cycle has length at
most m. Thus, for q=m!, a nonzero block of b^q can only follow a cycle
and return to its initial index. Consequently b^q is diagonal, and hence

    b^q = lambda id_V.

If lambda=0, b is nilpotent. Otherwise lambda^(-1)b^(q-1) is its inverse
in E. This proves the dichotomy, including m=1. The large power q is only
used to establish the dichotomy; it is not the final radical bound.

## 2. A stronger finite-block nilpotence lemma

Continue with the preceding setup and put N={f in E:lambda(f)=0}. Suppose
N is spanned as a vector space by noninvertible elements b having at most
one nonzero block in each row and column. Then

    N=rad E,    E/N=k,    N^m=0.

Proof. Each spanning element is nilpotent by Section 1. A product
b_l ... b_1 still has at most one nonzero block per row and column.
If it had a nonzero diagonal block, its diagonal would be a nonzero scalar
identity. Every row and column would already be occupied, so the entire
product would equal that scalar identity. Then b_1 would have a left
inverse. This is impossible for a nilpotent linear map on the nonzero
space V: a left inverse makes it injective, and its powers would remain
injective. Thus every such product has zero diagonal.

In particular N^2 is contained in N. Since E=k id_V direct-sum N, it
follows that N is an ideal and E/N=k.

If a product of m spanning elements had a nonzero block, its unique chain
of block indices would visit m+1 positions in one fibre. Some index would
repeat. The corresponding consecutive subproduct would have a nonzero
diagonal block, contradicting the preceding paragraph. A contiguous block
composition of a nonzero composition is nonzero, and partial-permutation
support ensures that there is no competing chain to cancel it. Expanding
products of sums gives N^m=0. The nilpotent ideal and field quotient imply
N=rad E.

The earlier zero-column lemma is a special case, since a zero column indexed
by a nonzero V_i prevents invertibility. The new lemma requires no zero
column and no classification of the possible partial permutations.

## 3. Coverings under the original isomorphism hypothesis

Let pi:R -> A be a Galois covering with group G acting freely on objects,
let X have finite nonempty support S and End_R(X)=k, and assume

    X isomorphic to X composed with g implies g=1.

Composition with g or g^(-1) gives equivalent formulations of this
condition. Put M=pi_*X and m=max_a |S intersect pi^(-1)(a)|.

The direct block extraction in the
[finite-block covering note](2026-09-10-200823-covering-push-down-by-finite-blocks.md)
gives End_A(M)=direct-sum_g E_g. An element of E_g has blocks

    u_x:X(x) -> X(gx),    u_y X(f)=X(gf)u_x

for every R-morphism f:x -> y. Each E_g consists of partial-permutation
block matrices; E_1=End_R(X)=k; and E_g has zero diagonal for g!=1.

If an element of E_g were invertible, its block positions would give a
permutation of S, and every occupied block would be an isomorphism. To see
this, injectivity excludes an empty column, surjectivity excludes an empty
row, and one block per row and column then gives the assertion blockwise.
In particular gS=S. The displayed equations would make the u_x a natural
isomorphism X -> X composed with g, also at objects outside S, where both
spaces are zero. The stabilizer hypothesis excludes this for g!=1.

Section 2 therefore gives

    End_A(M)/rad End_A(M)=k,
    (rad End_A(M))^m=0,
    dim_k M=dim_k X.

This recovers the full isomorphism-stabilizer scope of the original
push-down theorem, with bound m in place of the previous bound by the
number of contributing group elements. It does not assume that G is
torsion-free. Torsion-freeness is still one way to verify the stabilizer
condition from a finite nonempty support in the main theorem.

## 4. The small amount of cycle geometry still needed

Let D have underlying unoriented multigraph an r-cycle, r>=2, and let
p:D -> Q be injective separately on incoming and outgoing arrows at each
vertex. The two edges of a two-vertex cycle are distinct. Form the matching
quiver H: its vertices are pairs (j,i) with p(j)=p(i), and its arrows pair
equally labelled arrows of D, with paired sources and targets.

Local injectivity makes both projections H -> D injective on incident
edges. Hence every component is a path or a cycle. A walk without immediate
reversal projects to walks without immediate reversal on D. After the
first edge, each projection must continue around its cycle, using the
other edge at every step. Neither projection repeats a vertex before r
steps, and after r steps the pair of positions returns to its initial
value. Thus both projections of each component are vertex-injective:
paths have at most r vertices and cycles have exactly r vertices. This
argument uses actual edges and includes r=2.

The diagonal pairs form one whole component Delta, since local injectivity
forbids an off-diagonal arrow incident with a diagonal pair. These are all
the geometric facts used below. In particular, we do not need to decide
whether a path could have r vertices or which directions the projections
follow around the cycle.

## 5. Invertibility forces an actual symmetry

Let X be a D-representation with End_D(X)=k and with every arrow map
nonzero. In particular every vertex space is nonzero. Form M=p_*X.
Grouping endomorphism blocks by components C of H gives

    E=End_Q(M)=direct-sum_C E_C,    E_Delta=k id_M.

Indeed, for a Q-arrow c and a block slot, each side of the endomorphism
equation has at most one term by local injectivity. If both occur, the
two endomorphism blocks are joined by an H-arrow; if only one occurs,
it is a condition on that single block. Retaining a component preserves
all equations. Section 4 gives at most one block per row and column in
each E_C. In particular every diagonal part of an element of E is scalar.

Suppose F in E_C is invertible. Its block positions give a permutation
sigma of D_0 with p sigma=p, and its blocks

    F_i:X(i) -> X(sigma(i))

are isomorphisms. For any D-arrow beta:i -> j with label c, examine
the block of F M(c)=M(c) F from X(i) to X(sigma(j)). Its left side is
F_j X(beta), which is nonzero. On the right, the only possible term comes
from an arrow alpha:sigma(i) -> sigma(j) labelled c. Hence this arrow
exists, and

    F_j X(beta) = X(alpha) F_i.

The arrow alpha is unique by local injectivity. This assignment is
injective on arrows: two arrows with the same assigned alpha have the same
source and label, so are equal. Finiteness makes it bijective. Together
with the vertex permutation it defines a quiver automorphism sigma with
p sigma=p. The displayed equations say precisely that the F_i give an
isomorphism X -> sigma^*X, where (sigma^*X)(i)=X(sigma(i)).

Consequently, if X is not isomorphic to any nonidentity such sigma^*X,
every E_C with C!=Delta consists of noninvertible elements. Otherwise the
preceding construction would force sigma=id and therefore put F's nonzero
blocks in Delta, contrary to C!=Delta. Applying Section 2 gives

    End_Q(M)/rad End_Q(M)=k,
    (rad End_Q(M))^m=0,    m=max_q |p^(-1)(q)|.

This proves the nonzero-arrow version of the general winding theorem
without the sharp path bound, primitive-word argument, or split-monomorphism
analysis. Claim 2 also allows zero arrow maps; its full scope remains
supported by the earlier matching proof. The extra hypothesis here costs
nothing for the large-module construction that follows.

## 6. Mark the source instead of taking a primitive root

Let B=kQ/I be finite-dimensional monomial, and let w be a nonempty
cyclically reduced closed walk whose powers avoid I on directed segments.
Its cycle D has mixed orientation: an entirely directed cycle would give
arbitrarily long paths outside I, contradicting admissibility. Thus r>=2
and D has a source u. Cyclic reduction gives local injectivity of p:D -> Q.

Choose a large Kronecker brick (V,W;a,b) with dim V=dim W=kappa and
a,b injective, from the previously audited Goebel--Simson input. Put V at
u, W at every other vertex, a,b on the two arrows leaving u, and identities
on all remaining arrows. Deleting u leaves a connected path of identity
maps. Therefore the endomorphism equations are exactly those of the
Kronecker brick, and End_D(X)=k. Every arrow map is nonzero.

Neither a nor b is an isomorphism. For example, if a were invertible,
the Kronecker endomorphism algebra would identify with the centralizer
of a^(-1)b in End_k(V). If this operator were nonscalar, the centralizer
would contain independent elements 1 and a^(-1)b. If it were scalar,
the centralizer would be all of End_k(V), again larger than k since V
is infinite-dimensional. The same argument applies to b.

The only nonisomorphism arrows of X are therefore the two arrows leaving
u. If X is isomorphic to sigma^*X, sigma preserves this pair of arrows
and hence fixes their common source u. A label-preserving automorphism of
a connected locally injective winding that fixes one vertex is the
identity: uniqueness by label fixes each incident arrow and its other
endpoint, and this propagates through the connected graph.

Section 5 applies. The arrow matrices also satisfy I: a path block follows
a unique directed path in D, whose image is a directed segment of a power
of w; a path in I therefore has every block zero. Hence M is a B-module,
End_B(M)=End_Q(M), and dim M=r kappa=kappa. We obtain the original
radical bound m=max_q |p^(-1)(q)| for w itself, even when w is a proper
power. No primitive-root reduction is required.

## Canonical implications

This is an agent proof, not owner-checked. The new ingredient is the
nilpotent-or-invertible dichotomy for component matrices and its use in
the common nilpotence lemma. The marked-source construction and its
symmetry argument already occur in the
[original direct winding note](2026-09-09-150039-direct-band-winding-without-coverings.md).
Their reuse here removes the longer split-map argument from that proof
and removes the primitive-word geometry from the later proof.

For Claim 1, the band case can now use the marked-source construction
directly and the tame concealed case uses the same finite-block lemma.
For Claim 2, this is an alternative proof when arrow maps are nonzero;
the existing general statement with only nonzero vertex spaces is retained.
No new catalog claim is needed for the internal matrix lemma. The earlier
midpoint bound remains a valid stronger geometric fact, but is not needed
for this route through the main theorem.

The support-stabilizer restriction of the
[previous block proof](2026-09-10-200823-covering-push-down-by-finite-blocks.md)
is removed here while keeping its sharper covering bound. All statements
allow arbitrary-dimensional vertex spaces. No computation, new source
claim, manuscript edit or writing-state change is made.
