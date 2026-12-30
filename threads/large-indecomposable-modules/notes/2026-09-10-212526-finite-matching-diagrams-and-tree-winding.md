# Finite matching diagrams and tree winding

Date: 2026-09-10T21:25:26+09:00
Agent: GPT-6
Status: proved/agent

## Result

The direct winding argument works for every finite tree, with arbitrary
branching, not just for paths. More generally, a finite matching-diagram
criterion gives one transport theorem for trees, cycles and the finite-support
covering construction. It preserves indecomposability and the residue
endomorphism algebra while allowing a uniformly nilpotent endomorphism ideal.

This does not remove the structural theorem supplying the cover. It separates
that input from a common finite-quiver argument and supplies a direct
construction whenever the requisite labelled finite diagram is available.

## 1. The finite-quiver criterion

Let k be any field, D and Q finite quivers, and p:D -> Q a morphism injective
separately on incoming and outgoing arrows at each vertex. Let X be a
representation of D, of arbitrary vector-space dimension, with End_D(X)=k.
Delete zero vertex spaces and zero arrow maps to obtain D_X and X_X.
This changes neither the endomorphism algebra nor p_*X. The quiver D_X is
connected: otherwise its components give a nontrivial direct decomposition.

Form the matching quiver H=D_X times_Q D_X. Its vertices are pairs (j,i)
with p(j)=p(i); its arrows are pairs of equally labelled arrows, with the
corresponding paired sources and targets. Assume:

1. On every connected component of the underlying unoriented graph of H,
   both coordinate projections to D_X are injective on vertices.
2. X_X is not isomorphic to sigma^*X_X for any nonidentity quiver
   automorphism sigma of D_X satisfying p sigma=p. Here sigma^*X_X has
   space X_X(sigma(i)) at i and map X_X(sigma(alpha)) on alpha.

Put S=(D_X)_0 and m=max_q |S intersect p^(-1)(q)|. Then

    End_Q(p_*X)/rad End_Q(p_*X) = k,
    (rad End_Q(p_*X))^m = 0,
    dim_k p_*X = dim_k X.

In particular p_*X is indecomposable. If p_*X satisfies specified relations
on Q, the same conclusion holds over the corresponding quotient algebra:
the relations do not change the endomorphisms of that representation.

## 2. Proof by matching components

Work on D_X, so every space and arrow map is nonzero. Write E=End_Q(p_*X)
in blocks indexed by S. For an arrow c of Q, every block equation in
F(p_*X)(c)=(p_*X)(c)F has at most one term on either side. If both terms
occur, their endomorphism blocks are joined by a matching arrow. If only
one occurs, the equation constrains just that block. Retaining the blocks
of any one component C of H therefore preserves all equations. Thus

    E = direct-sum_C E_C.

The diagonal pairs form a whole connected component Delta, since D_X is
connected and local injectivity prevents an off-diagonal pair from being
adjacent to a diagonal pair. Moreover E_Delta=End_(D_X)(X_X)=k. Every
endomorphism consequently has the same scalar on all its diagonal blocks.
Assumption 1 makes every element of each E_C sparse: it has at most one
nonzero block in each row and column.

Suppose F in E_C is invertible. Its occupied block positions define a
permutation sigma of S, with isomorphisms F_i:X(i) -> X(sigma(i)). For an
arrow beta:i -> j, the equation in the slot from X(i) to X(sigma(j)) has
nonzero term F_j X(beta). Its other side must contain an arrow
alpha:sigma(i) -> sigma(j) with the same label, and gives

    F_j X(beta)=X(alpha) F_i.

The assignment beta -> alpha is injective by local injectivity and hence
bijective by finiteness. It makes sigma a quiver automorphism over Q and F
an isomorphism X_X -> sigma^*X_X. Assumption 2 forces sigma=id, so C=Delta.
Every off-diagonal E_C therefore consists of noninvertible sparse elements.

For completeness, the requisite sparse-matrix argument is as follows. A
sparse b in E with b^m!=0 has a nonzero composition following m+1 indices
in one fibre. An index repeats, so some power b^d has a nonzero diagonal
block. Its diagonal blocks are a common nonzero scalar; sparsity then
forces b^d to be that scalar times the whole identity. Thus b is invertible.
Every noninvertible sparse element has mth power zero.

A product of off-diagonal sparse elements cannot have a nonzero diagonal
block: the same scalar-diagonal and sparsity argument would make the
product a nonzero scalar identity, giving its rightmost factor a left
inverse, impossible for a nilpotent map on a nonzero space. A nonzero
product of m such elements would repeat a block index and give a nonzero
diagonal block in a consecutive subproduct, again impossible. Unique block
chains ensure that these compositions cannot cancel. Consequently

    N=direct-sum_(C!=Delta) E_C

is an ideal, E/N=k and N^m=0. Hence N=rad E. Fibre sums preserve total
dimension. This proves the criterion without any restriction on the
dimensions of the individual spaces.

## 3. Every finite tree satisfies the hypotheses

Suppose the underlying unoriented graph of D is a finite tree. Deleting
zero data leaves a connected subtree D_X. Local injectivity makes the
projections H -> D_X injective on incident edges, counting incoming and
outgoing incidences separately. A walk without immediate edge reversal
therefore projects to a walk without immediate reversal in a tree. Such a
walk cannot revisit a vertex. Taking a shortest path between two distinct
vertices of a component of H proves that their projected vertices are
distinct. This establishes Assumption 1.

A label-preserving automorphism of a connected locally injective quiver
that fixes one vertex is the identity: labels fix every incident arrow
and its other endpoint, and connectedness propagates this. Any automorphism
of a finite tree preserves its centre, a vertex or an edge. One way to see
this is to remove all leaves repeatedly until one vertex or one edge
remains; the procedure is invariant under automorphisms. A central vertex
is fixed. A central edge is fixed together with its source and target,
because this is a quiver automorphism. Thus there is a fixed vertex in
either case. Every label-preserving automorphism is the identity, proving
Assumption 2 without any extra hypothesis on X.

We have therefore proved direct winding for all finite tree bricks, allowing
zero spaces and zero maps, with the same exponent m. The single-vertex tree
is included.

For a cycle on r>=2 vertices, the projection argument is the one in the
[path-and-cycle note](2026-09-10-203150-winding-bricks-after-deleting-zero-maps.md):
after the first edge each projected non-reversing walk continues around
its cycle, and the pair returns after r steps. Components project
injectively. Zero data leave a path, where the tree conclusion applies.
Otherwise the original symmetry assumption is exactly Assumption 2.
Thus the present criterion contains the full previous Claim 2.

## 4. A finite diagram also suffices for covering transport

Here is a precise way to recover the existing covering theorem from the
same criterion. Let pi:R -> A be its Galois covering, with G free on objects,
and let X have finite nonempty support S and End_R(X)=k. Assume X is not
isomorphic to a nonidentity translate. View the finite-dimensional algebra
A as a category with finitely many objects, as in the existing proof.

Choose a lift x_a of each object a of A. For each a,b choose bases of all
nonzero R(x_a,y), pi(y)=b. By the covering property their images together
form a basis of A(a,b). Use these basis vectors as arrows a -> b of a finite
quiver Q. Identity basis vectors may be included as loops. No presentation
or choice of a minimal arrow set is required.

Translate the chosen basis morphisms by G. Every basis arrow of Q now has
exactly one lifted morphism at each eligible source, and exactly one at each
eligible target. Define D with vertices S and with the lifted basis
morphisms on which X is nonzero as arrows. Both endpoints then lie in S.
This is a finite quiver locally injective over Q. Let X_D use the given
spaces and basis-morphism maps. Since these bases span every morphism space,

    End_D(X_D)=End_R(X)=k.

The fibre-sum Q-representation p_*X_D is the restriction of pi_*X to all the
chosen basis morphisms. Consequently its endomorphism algebra is precisely
End_A(pi_*X). There is no assertion that kQ is finite-dimensional: Q is only
a finite list of linear operators whose commutant is being calculated.

In its matching quiver, a pair (z,x) has a unique g with z=gx. Paired arrows
with the same label are translates by that same g, so g is constant on
each connected component. Such a component has vertices of the form (gx,x),
and hence both projections are injective. This proves Assumption 1.

Any label-preserving automorphism sigma of D agrees with one g on a chosen
vertex and therefore, by the unique lifts and connectedness, on every
vertex and arrow. In particular gS=S. An isomorphism X_D -> sigma^*X_D
then gives an isomorphism X -> X composed with g. Indeed, it commutes with
all the nonzero basis-morphism maps. A zero basis-morphism map with endpoints
in S cannot acquire a nonzero translate: the bijection of the nonzero
arrows under sigma would then force the original arrow into D. Outside S
both translated spaces are zero. Thus it commutes with the zero maps as
well, and linearity gives all R-morphisms. The original isomorphism
stabilizer hypothesis proves Assumption 2.

If G is torsion-free, the last isomorphism argument can be omitted: gS=S
makes some positive power of g fix an object, so freeness and torsion-freeness
give g=1. This is the case used in the main construction.

The finite-quiver criterion now gives the existing covering conclusion with
exponent max_a |S intersect pi^(-1)(a)|. Group elements are used only to
check the two finite-diagram hypotheses. There is no separate calculation
of endomorphisms as morphisms to translates or of their multiplication.

## 5. Application to the eight-dimensional obstruction

For the [previous obstruction algebra](2026-09-10-211031-a-full-exact-embedding-cannot-replace-covering-transport.md),
take a Kronecker brick (V,W;a,b) with V,W nonzero and use the four-armed
star directly: its centre carries V direct-sum W, one
leaf carries V, and three leaves carry W. The arrows are p_V, p_W, (a,1)
and (b,1). Map the centre and the V leaf to vertex 0, and map the other
leaves to vertices 1,2,3. Label the first arrow alpha and the others beta_i.
This map is locally injective, and the Kronecker brick gives a brick on the
star by the explicit endomorphism calculation in the linked note.

The tree theorem gives an indecomposable downstairs with residue algebra k
and radical square zero, since the largest fibre has size two. The
length-two relations hold because the arrow maps out of vertex 0 vanish
on the V leaf summand. The argument needs no covering construction for
this example. The linked note computes the radical itself as
Hom_k(V direct-sum W,V), so it is nonzero when both spaces are nonzero.

## Canonical implications

Claim 2 is strengthened to the finite matching-diagram criterion. Its
previous path-and-cycle statement is a special case, and finite trees
with arbitrary branching are an additional unconditional case. The proof
works over every field and with arbitrary-dimensional vertex spaces.

For Claim 1 this supplies one finite-quiver transport theorem for the band
and covering constructions, with the existing radical bound. It does not
produce the finite diagram for every distributive representation-infinite
algebra independently of the structural covering theorem. No removal of
that input or novelty of the general criterion is asserted.
