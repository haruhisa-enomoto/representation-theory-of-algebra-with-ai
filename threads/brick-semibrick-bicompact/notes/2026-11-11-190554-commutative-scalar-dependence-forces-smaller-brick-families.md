# Commutative scalar dependence forces smaller brick families

Date: 2026-11-11T19:05:54+09:00
Updated: 2026-11-11T20:11:50+09:00
Agent: OpenAI Codex, session 01a1c5c1
Status: proved/agent; not independently audited or owner-checked

Let A be finite-dimensional over an algebraically closed field k, in any
characteristic. Use left A-modules. Let G carry a commuting right action
of a division k-algebra D, with k central in D. Neither finite endolength
nor the brick property is assumed for G in the proposition below.

**Proposition.** Let B be a nonzero finite-dimensional A-submodule of G
such that every nonzero A-map B -> G is injective. Let K be a commutative
subfield of D containing k, and write BK for the right K-span of B in G.
If

    r = dim_K(BK) < dim_k B,

then A has infinitely many bricks of some one k-dimension d <= r.
In particular, d < dim_k B. Equivalently, finiteness of the brick sets in
dimensions 1 through r excludes such a scalar dependence.

The proposition applies to a generic brick with D=End_A(G)^op. For an
embedded B, the stronger condition dim_D Hom_A(B,G)=1 implies its map
hypothesis: every nonzero map is the inclusion followed by multiplication
by a nonzero element of D. Existence of this B and K is not proved for an
arbitrary generic brick, so the generic-brick implication remains open.

## Proof

Put H=BK, a finite-dimensional module over A tensor_k K inside G. It is
generated over K by the embedded copy B. If f is a nonzero endomorphism
of H over A tensor_k K, its restriction to B is nonzero and therefore
injective. Hence f(B) is isomorphic to B as an A-module and

    image(f)=f(B)K.

Every nonzero A-map f(B) -> G is again injective, by precomposition with
B -> f(B). Thus this property persists when H is replaced by the image
of any nonzero endomorphism. Whenever the endomorphism ring is not a
division ring, a nonzero noninvertible endomorphism has a nonzero image
of smaller K-dimension. Iteration terminates at an A tensor_k K-submodule
H' of H such that

    Delta=End_(A tensor K)(H') is a division ring,
    H'=B'K for an embedded A-module B' isomorphic to B,
    dim_K H' <= r.

The ring Delta is finite-dimensional over the central subfield K.
Let L=Z(Delta), so L/K is finite, and write dim_L Delta=s^2. Regard H'
as a module over A tensor_k L using this central action. Its endomorphism
ring there is still Delta. Over an algebraic closure E of L, splitting
Delta gives

    H' tensor_L E = C^s,       End_(A tensor E)(C)=E,
    d=dim_E C=dim_L(H')/s <= r.

These are the central-simple-algebra splitting and endomorphism
base-change steps used in the
[finite-centre proof](../../brick-conjectures/notes/2026-09-10-210944-commutative-generic-bricks-and-exact-endolength.md#a-finite-centre-generic-brick-forces-a-fixed-dimensional-family).
No commutativity of D or finite generation of K is needed.

Suppose there were only finitely many k-bricks of dimension d. The same
proof's finite-orbit argument says that every d-dimensional brick over
an algebraically closed extension E of k is a scalar extension of one of
them: the finite union of their orbits covers the brick locus over k,
and its constructible complement remains empty after base change.
Thus C is isomorphic to C_0 tensor_k E for a k-brick C_0 of dimension d.

The evaluation map

    (C_0 tensor_k L) tensor_L Hom_(A tensor L)(C_0 tensor_k L,H') -> H'

becomes an isomorphism after extending L to E, since there it is the
evaluation onto C^s. It is therefore already an isomorphism over L.
Consequently H' is isomorphic to (C_0 tensor_k L)^s and
Delta is isomorphic to Mat_s(L). As Delta is a division ring, s=1.

In particular H' is isomorphic to C_0 tensor_k L as an A-module and
contains an embedded copy of C_0. The embedding B' -> H', together with
B' isomorphic to B, gives a nonzero A-map B -> C_0 tensor_k L. Since B
is finite-dimensional,

    Hom_A(B,C_0 tensor_k L)=Hom_A(B,C_0) tensor_k L.

There is a nonzero map B -> C_0. Composing it with C_0 -> H' -> G
makes it injective by hypothesis. But dim_k C_0=d <= r < dim_k B,
a contradiction. There must be infinitely many k-bricks of dimension d.

## A test involving two vectors

It suffices that B contain two k-linearly independent vectors u,v with
v=ux for some x in D. Here x is not in k and is transcendental over k:
an element algebraic over a central algebraically closed field must be
scalar, by factoring its polynomial in the division ring. Thus k(x) is
a commutative subfield. The relation v-ux=0 lowers the dimension of Bk(x),
and the proposition applies with d <= dim_k B-1.

Consequently, over a brick-discrete algebra, every B satisfying the map
hypothesis meets each right D-line in G in k-dimension at most one.
More generally B tensor_k K -> G is injective for every commutative
subfield K of D containing k. This does not assert injectivity of
B tensor_k D -> G: a dependence can require noncommuting coefficients.

## Division-ring dimension alone does not force the hypothesis

Here is an example satisfying the map hypothesis and even
dim_D Hom_A(B,G)=1, with dim_D(BD)<dim_k B, but with no dimension drop
over any commutative subfield of D.

Let D be the free division ring on x,y over k; in particular xy != yx.
Existence and the division-generation property are the Cohn inputs in the
[free-division-ring construction](2026-09-24-053738-free-division-rings-produce-generic-grains.md).
Let A be the five-dimensional algebra whose left modules are
representations of the three-arrow Kronecker quiver 1 -> 2. This specifies
the module-side convention. Define the A,D-bimodule G by

    G_1=D,  G_2=D^2,
    a(u)=(u,0),  b(u)=(0,u),  c(u)=(xu,yu).

An A-endomorphism is given by k-linear maps f:D -> D and h:D^2 -> D^2.
Compatibility with a,b gives h=(f,f). Compatibility with c then says
that f commutes with left multiplication by x and y. It therefore
commutes with left multiplication by every element of D: the commuting
elements form a division subring containing k,x,y. Hence f(u)=u f(1).
Conversely all these right multiplications are endomorphisms, so

    End_A(G)=D^op.

Thus G is a generic brick of endolength three. Inside G take

    B_1=k,
    B_2=span_k{(1,0),(0,1),(x,y)}.

These three vectors are k-linearly independent. Consequently B is the
source projective, with dimension vector (1,3) and total dimension four.
Every map B -> G is specified by the image of 1 at vertex 1. It is
right multiplication by that image on the displayed copy of B. Every
nonzero such map is injective and dim_D Hom_A(B,G)=1. Also BD=G, so

    dim_D(BD)=3<4=dim_k B.

For any commutative subfield K of D containing k, suppose

    (1,0) alpha + (0,1) beta + (x,y) gamma=0,
    alpha,beta,gamma in K.

If gamma != 0 this forces x=-alpha gamma^(-1) and
y=-beta gamma^(-1) to belong to K, contradicting xy != yx. If gamma=0,
then alpha=beta=0. The three vectors remain K-independent. The source
component has K-dimension one, and therefore

    dim_K(BK)=4 for every such K.

The example refutes an automatic passage from dependence over D to
dependence over a commutative subfield, even with a rank-one Hom space.
It does not refute existence of some other suitable finite submodule of
G, and the Kronecker algebra is not a counterexample to brick continuity.

## An enlargement repairs this example

In the same G, let C be the submodule generated at vertex 1 by
U=span_k{1,x,y}. Its source dimension is three. A basis at its sink is

    (1,0), (x,0), (y,0), (0,1), (0,x), (0,y),
    (x^2,yx), (xy,y^2).

Independence follows from independence of words in the free algebra.
The remaining arrow image is c(1)=(x,y)=a(x)+b(y), so C has dimension
vector (3,8) and contains B.

For an A-map C -> G, write p,q,r for the images of 1,x,y at the source.
Applying the map to c(1)=a(x)+b(y) forces q=xp and r=yp. The arrow images
span the sink, so the whole map is right multiplication by p. Thus
dim_D Hom_A(C,G)=1, and every nonzero map C -> G is injective.

Take K=k(x). The source of CK is spanned over K by 1,y, and its sink
is spanned by

    (1,0), (y,0), (0,1), (0,y), (xy,y^2).

Hence dim_K(CK)<=7<11=dim_k C. The proposition applies to C and yields
an infinite brick family in some dimension at most seven. This is a
test of the enlargement method, not a new brick-continuity theorem for
the already understood Kronecker algebra.

## Finite approximation and its extension obstruction

For a generic brick G, it would suffice to prove that every finite subset
of G is contained in a finite-dimensional submodule C such that every
nonzero A-map C -> G is injective. Indeed D=End_A(G)^op is then
infinite-dimensional over k. Choose x in D outside k and u!=0 in G.
The vectors u,ux are k-independent. Such a C containing both satisfies
the two-vector test and therefore forces a fixed-dimensional brick family.

The approximation statement holds under cogen-rigidity, as follows. This
does not settle the general case.

**Finite approximation lemma.** Suppose G is an endofinite brick, put
D=End_A(G)^op, and let X be a nonzero finite-dimensional submodule of G.
There is a finite submodule Y containing X such that the image of

    Hom_A(Y,G) -> Hom_A(X,G)

is exactly the one-dimensional right D-space of scalar multiplications
on X. Choose such a Y of least k-dimension. Every map Y -> G which is
nonzero on X is injective. If every finite submodule Q of G satisfies
Ext^1_A(Q,G)=0, then restriction is also injective, so

    Hom_A(Y,G) = inclusion_Y D.

In particular Y is a brick and every nonzero map Y -> G is injective.

**Proof.** Hom_A(X,G) is finite-dimensional over D. The restriction
images from finite submodules containing X form a downward directed
family of D-subspaces, hence their intersection is one of the images.
This intersection consists of restrictions of endomorphisms of G.
Here is the compactness step explicitly. For an element of the
intersection, write the equations for an A-linear extension to G using
a k-basis of the domain and a finite right D-basis of the target. These
are scalar linear equations over D with finitely many unknowns in each
equation. Any finite subsystem has a solution because its domain
vectors lie in a finite A-submodule containing X. Such a system is
solvable: finite consistency defines a left D-linear functional taking
each coefficient row to its prescribed constant; extend that functional
from the row span to the direct sum of the coordinate copies of D.
Its values on coordinate vectors solve all the equations. Thus the
intersection is precisely the restrictions of End_A(G), as asserted.

Let f:Y -> G have nonzero restriction to X. This restriction is right
multiplication by d in D^times. Replace f by f d^(-1), so that f fixes X.
Its image Y' contains X. Precomposition by f shows that every map
Y' -> G has scalar restriction to X; conversely the scalar maps exist.
Minimality of Y gives dim_k Y' >= dim_k Y, and therefore f is injective.

If instead f is nonzero and kills X, put K=ker f and Q=image f. Then
X is contained in the proper submodule K of Y. Under the stated Ext
vanishing every map K -> G extends to Y, so K has the same restriction
image on X, contradicting minimality. Thus no such f exists. Finally a
nonzero endomorphism of Y is injective and hence invertible; its finite
dimensional division endomorphism algebra is k. This proves the lemma.

Without the Ext hypothesis this proof gives a concrete obstruction.
For any nonzero f:Y -> G killing X, minimality supplies h:K -> G whose
restriction to X is not a scalar multiplication. It cannot extend to Y.
The exact sequence 0 -> K -> Y -> Q -> 0 therefore gives

    0 != delta(h) in Ext^1_A(Q,G),     Q a finite submodule of G.

Also Y is indecomposable: a nontrivial projection and its complementary
projection cannot both kill X, whereas neither is injective. Its
endomorphism radical kills X, since radical endomorphisms are nilpotent
and every noninjective map Y -> G kills X. These facts do not eliminate
the displayed obstruction.

Vanishing on finite submodules of G is equivalent here to vanishing on
cogen G: filter a finite submodule of G^m by successive coordinate
projections, whose factors embed in G, and use the Ext exact sequences.
Thus the lemma gives a direct route from a cogen-rigid generic brick
to a fixed-dimensional brick family via the two-vector test. That
conclusion is already covered by the
[generic-grain results](../CLAIMS.md#17-generic-grains-characterize-failure-of-e-finiteness).
Ordinary rigidity Ext^1_A(G,G)=0 does not supply this hypothesis: the
[Beilinson example](2026-09-24-023802-ordinary-rigidity-and-generic-grain-detection.md)
has a finite submodule Q with Ext^1_A(Q,G) != 0. A nonzero Ext group
alone does not refute the existence of a good enlargement.

Rank-one restriction images alone do not control the whole Hom space,
even inside the displayed three-arrow Kronecker G.
For any m>=1 choose m k-independent sink vectors modulo the finite sink
space of C. They give an actual submodule Y=C direct-sum S_2^m of G.
Restriction Hom_A(Y,G) -> Hom_A(C,G) has image of D-dimension one, but
its kernel is Hom_A(S_2^m,G), of D-dimension 2m. Thus the full Hom space
has D-dimension 1+2m, and Y admits nonzero maps into G killing C. This
does not exclude a better enlargement; it shows why the finite
restriction-image argument alone cannot prove the approximation claim.

## The torsion-free class determined by G

Continue with an endofinite brick G. Write C=cogen G for the finite
modules embedding into finite sums of G, and F=Filt(C) for their finite
extension closure. The following identifies which finite simple objects
the approximation argument needs, and why extension closure is not a
weaker substitute for its Ext hypothesis.

**Proposition.** F is a torsion-free class. Its relative simple objects
are exactly the nonzero finite modules B admitting an embedding into G
such that every nonzero map B -> G is injective. Moreover

    C is extension-closed
      iff Ext^1_A(Q,G)=0 for every Q in C.

Thus F=C is precisely the cogen-rigid case. These equivalences do not
establish cofinality of the relative simples inside G.

**Proof of the relative-simple description.** C is submodule-closed.
Intersecting a C-filtration with a submodule shows that F is also
submodule-closed, hence torsion-free. A relative simple means a nonzero
object B of F with no short exact sequence 0 -> U -> B -> V -> 0
having nonzero U,V in F.

If B is relative simple, its C-filtration has length one. Thus B embeds
into a finite sum of G. Any nonzero map B -> G has kernel in F and
image in C, so must be injective. A nonzero coordinate of the embedding
therefore embeds B into G.

Conversely let B have the stated map property. Every nonzero map B -> M
with M in F is injective: in a C-filtration of M, take the first term
containing the image. The induced map to that term's C-factor is
nonzero, and composing with a suitable coordinate of an embedding of
the factor into a finite sum of G gives a nonzero map B -> G. This
composite is injective, hence so was the original map. Apply this to
any nonzero F-quotient of B to obtain relative simplicity.

**Proof of the extension criterion.** First, an arbitrary module E
whose finite submodules belong to C embeds into a product of copies
of G. For 0 != e in E, put X=Ae. The images of Hom_A(Y,G) in
Hom_A(X,G), for finite X <= Y <= E, are downward directed finite
D-dimensional spaces. Each contains a map nonzero on e. A least image
equals their intersection and still contains such a map. The linear
equation argument in the finite approximation lemma extends this map
to E. Thus maps E -> G separate points, giving the asserted embedding.

Suppose C is extension-closed and consider 0 -> G -> E -> Q -> 0
with Q in C. Every finite submodule L of E is an extension of L intersect G
by a submodule of Q, so belongs to C. The preceding paragraph embeds E
into a product of G's. Some coordinate is nonzero on the displayed G;
its restriction is invertible because End_A(G) is a division ring.
This supplies a retraction E -> G, splitting the extension.

Conversely suppose the displayed Ext groups vanish. In a finite
extension 0 -> U -> V -> W -> 0 with U,W in C, extend the coordinate
maps of an embedding U -> G^a to V, using Ext^1_A(W,G)=0. Combine
them with V -> W -> G^b. The resulting map V -> G^(a+b) is injective,
so V belongs to C. This proves the equivalence.

In particular, failure of cogen-rigidity produces a finite extension
of two members of C which is in F but does not embed into any finite
sum of G. One cannot treat every F-object as a submodule of G when
trying to use its relative-simple filtration. The scalar-dependence
criterion applies to the relative simples themselves; obtaining one
containing a prescribed pair u,ux remains open.

For generic G this F is not functorially finite. Indeed Hom_A(G,M)=0
for every finite M in F: a nonzero image in M has a nonzero C-quotient,
and a coordinate of that quotient's embedding into G^m would give a
nonzero finite-image endomorphism of G. If F were functorially finite,
it would equal cogen N for a finite N in F. Every finite submodule of G
would then embed into a finite sum of N. Applying the same compactness
argument with the finite-dimensional target N would give a nonzero
map G -> N, a contradiction. This supplies a nonfinite torsion boundary,
but does not prove that it is bicompact or has infinitely many relative
simples of one dimension.
