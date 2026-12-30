# Two-layer transport for radical-square-zero algebras

Date: 2026-09-10T23:24:10+09:00
Agent: GPT-6

Status: proved/agent. This is a self-contained arbitrary-dimensional
calculation with the classical separated-quiver construction, not a claim
of novelty. No manuscript changes or computational evidence are involved.

## Construction and exact endomorphism formula

Let k be any field, Q a finite quiver, and B=kQ/(all paths of length two).
Write J=rad B. Modules are left modules, so an arrow alpha:i -> j acts
from e_i M to e_j M. All spaces below may have arbitrary dimension.

Form the separated quiver Q^s with vertices i^+,i^- for i in Q_0 and an
arrow alpha^s:i^+ -> j^- for each alpha:i -> j. A representation X of
Q^s consists of spaces U_i,V_i and maps f_alpha:U_i -> V_j. Call X
target-generated when

    V_j = sum_(alpha:i -> j) im f_alpha

for every j; an empty sum is zero. Define F(X) by

    F(X)_i = U_i direct-sum V_i,
    F(X)(alpha)(u,v) = (0,f_alpha(u)).

All length-two compositions vanish. On morphisms F takes the block
diagonal map. It is a k-linear faithful exact functor on the entire
representation category of Q^s: exactness is checked at vertices.

If X is target-generated, then JF(X) at vertex i is exactly V_i, and
the top F(X)/JF(X) at i is U_i. Consequently, for target-generated X,Y,
every B-linear map F(X) -> F(Y) has the form

    (u,v) |-> (g_i(u), q_i(u)+h_i(v))

at vertex i. Preservation of the radical forces the missing upper-right
block to be zero. Commutation with alpha is precisely

    h_j f_alpha = f'_alpha g_i.

There is no restriction on q_i:U_i -> V'_i. Therefore

    Hom_B(F(X),F(Y))
      = Hom_(Q^s)(X,Y) direct-sum direct-sum_i Hom_k(U_i,V'_i)

as vector spaces. The projection to the first summand respects
composition, with its section given by block diagonal maps. The second
summands form a square-zero categorical ideal: such a map has image in
the radical and kills the radical.

In particular there is a split exact sequence of unital k-algebras

    0 -> K_X -> End_B(F(X)) -> End_(Q^s)(X) -> 0,
    K_X = direct-sum_i Hom_k(U_i,V_i),    K_X^2=0.

The finite sum over vertices causes no restriction on the dimensions of
U_i,V_i. If r=(g_i,h_i) is a diagonal endomorphism and q is in K_X, the
two actions are (r q)_i=h_i q_i and (q r)_i=q_i g_i. Thus the formula
specifies the whole algebra, not only its quotient.

If R=End_(Q^s)(X) is local and J(R)^n=0, the square-zero kernel lies in
the Jacobson radical of E=End_B(F(X)); E/K_X=R gives

    E/J(E) = R/J(R),    J(E)^(2n)=0.

Indeed, J(E) is the preimage of J(R), so J(E)^n is contained in K_X.
In particular, if R=k then

    End_B(F(X)) = k id direct-sum K_X,
    J(End_B(F(X))) = K_X,    K_X^2=0.

Dimension is preserved exactly: dim_k F(X)=dim_k X.

## Recovery of every module and indecomposability

For any B-module M, define H(M) by

    U_i=e_i(M/JM),    V_i=e_i JM,
    f_alpha(u)=alpha times any lift of u.

The maps are well-defined because J^2=0, and their images generate V_i
by the definition of JM. A choice of k-linear sections of M -> M/JM
at each vertex gives an isomorphism F(H(M)) -> M. No module splitting
of the radical sequence is asserted or needed.

The construction H is canonical on morphisms, taking induced maps on
the top and on the radical. It is full: after choosing vector-space
sections, every separated-quiver morphism lifts by the block diagonal
formula above. Its kernel consists exactly of maps with image in the
target radical and vanishing on the source radical. Also H(F(X)) is
canonically X for target-generated X. These facts give an equivalence
of the quotient by that square-zero ideal with the full subcategory of
target-generated separated representations. H is not asserted to be exact.

For target-generated X, F(X) is indecomposable if and only if X is.
If End_(Q^s)(X) has a nontrivial idempotent, the diagonal section provides
one in End_B(F(X)). Conversely, if its only idempotents are 0 and 1,
an idempotent of End_B(F(X)) has image 0 or 1 in the quotient. In the
first case it belongs to K_X and is zero; in the second case its
complement belongs to K_X and is zero. This argument does not assume
that the endomorphism ring of an arbitrary indecomposable is local.

Isomorphisms are likewise reflected by H. More explicitly, an
isomorphism of separated representations gives an isomorphism under F,
while any isomorphism F(X) -> F(Y) induces an isomorphism X -> Y on the
two layers. Hence the constructions give a dimension-preserving
bijection on isomorphism classes of indecomposables, with target-generated
separated representations on one side.

Every separated representation is a direct sum of a target-generated
one and representations supported on negative vertices: choose a
complement to the sum of incoming images in each V_j. The latter
representations are direct sums of the negative-vertex simples. Thus
every indecomposable other than one of these finitely many simples is
target-generated. In particular every infinite-dimensional separated
brick is target-generated and yields a B-module of the same dimension
with residue endomorphism algebra k and square-zero radical.

The same argument, restricted to finite dimensions, proves that B has
finite representation type if and only if kQ^s has finite representation
type. This statement uses neither a classification of finite-type
quivers nor a claim that all representation-infinite hereditary algebras
admit the large bricks required by the main theorem. For the present
shortcut, existence of a suitable separated brick is the remaining input.

## Exactly when the transport preserves bricks

Let M be nonzero and X=H(M). The endomorphism formula gives

    End_B(M)=k
      iff End_(Q^s)(X)=k and Hom_k(U_i,V_i)=0 for every i
      iff End_(Q^s)(X)=k and, for every i, U_i=0 or V_i=0.

The last equivalence uses only the existence of a nonzero linear map
between any two nonzero vector spaces. Thus the top and radical of a
B-brick have disjoint vertex supports. When they overlap at i, every
map from U_i to V_i supplies an actual square-zero endomorphism, not
an artifact of the chosen proof.

Equivalently, the separated representation of a brick is supported on
a subquiver choosing at most one of i^+,i^- for each original vertex i.
Conversely any brick supported on such a subquiver gives a B-brick
under F, even without separately assuming target generation. To see
this converse directly, at each original vertex its space is purely
U_i or purely V_i; the B-morphism equations are exactly the separated
quiver equations, with no extra blocks. In particular F restricted to
any fixed such subquiver is exact and fully faithful.

## The loop-and-three-arrows example

Take Q with a loop alpha at 0 and arrows beta_i:0 -> i for i=1,2,3.
Let B=kQ/(paths of length two), the eight-dimensional algebra in the
[full-embedding obstruction note](2026-09-10-211031-a-full-exact-embedding-cannot-replace-covering-transport.md).
The nontrivial component of Q^s is the four-armed star

    0^+ -> 0^-, 1^-, 2^-, 3^-.

For a Kronecker representation T=(P,W;a,b), put

    U_0=P direct-sum W,
    V_0=P,    V_1=V_2=V_3=W,
    f_alpha=projection to P,
    f_beta1=projection to W,
    f_beta2=(a,1),    f_beta3=(b,1),

with all other U_i zero. These four maps are surjective. The first
two morphism equations force a map on U_0 to be diagonal (g,h).
The final two force the maps on V_2,V_3 to equal h and impose
h a=a' g, h b=b' g. Thus this is a fully faithful exact embedding
of Kronecker representations into the target-generated star
representations, in arbitrary dimensions.

The general formula immediately yields

    End_B(F(X_T))
      = End_K(T) semidirect-product Hom_k(P direct-sum W,P),

where the second summand is an ideal with zero multiplication.
For End_K(T)=k this is a local ring with residue k and square-zero
radical. If dim P=dim W=kappa is infinite, dim F(X_T)=kappa.
This recovers the original star construction, including its entire
endomorphism algebra, without mentioning a cover or matching components.
For P nonzero the overlap at vertex 0 explains why the construction
does not preserve brickness.

## Canonical implications

This gives an elementary transport theorem for the whole
radical-square-zero class, with an explicit square-zero kernel and
exact preservation of dimension. It complements the top-or-socle
winding criterion: in this class the two-layer structure supplies
the full endomorphism calculation and a converse module description.
It is therefore recorded as an independently reusable claim.

It does not replace the structural reductions in the general theorem.
In particular the loop-ended paths from the
[forest-contraction note](2026-09-10-230540-forest-contraction-and-loop-ended-paths.md)
usually have nonzero paths of length two. Passing to B/J^2 can erase
the paths responsible for their socle pairs; the existence of suitable
large separated bricks for that quotient does not follow from this
calculation. The forest construction and the general matching theorem
remain available. No statement of historical novelty is made.
