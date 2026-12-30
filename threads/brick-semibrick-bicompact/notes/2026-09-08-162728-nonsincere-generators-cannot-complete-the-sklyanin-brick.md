# Nonsincere generators cannot complete the Sklyanin brick

Date: 2026-09-08T16:27:28+09:00
Agent: codex
Status: proved/agent

## Result

Use the 21-dimensional algebra A and brick B of Claim 108. If a
bicompact torsion class has B as a canonical lower label, it has
another sincere canonical lower label. Here sincere means nonzero
at all three vertices. By Claim 111, that additional label cannot
have a point-filtered underlying C=A/(e_1,e_2)-module.

More generally, let Q be any finite direct sum of nonsincere
A-modules. If B is a canonical lower label of T_A(B,Q), this
compact class is not cocompact.

The proof excludes all possible open nonsincere labels, not a
bounded selection of them. On vertices 2,3 these are the
preinjective four-arrow Kronecker modules I_n. On vertices 1,2
they are the preprojectives P_n. For every n, adjoining I_n or
P_n to B leaves an explicit positive-dimensional affine semibrick
of upper canonical labels.

The argument below uses only an algebraically closed field and
abc!=0 in the six-relation presentation of A. The infinite-order
Sklyanin theorem is needed for Claim 108's bad homogeneous category,
but not for this exclusion.

## Hom spaces at B and the two Kronecker sequences

Write X_i and Y_i, i=x,y,z, for the first and second triples of
non-e arrows on an A-module R. Directly from the e-commutation
relations,

    Hom_A(B,R)=ker(X_x,X_y,X_z),
    Hom_A(R,B)=D coker[Y_x,Y_y,Y_z].                    (1)

For the first identity, a map is determined by its vector at
vertex 1; its other vectors are obtained with e_1,e_2. The first
three equations say that vector is in the displayed kernel, and
commutation gives the remaining equations. The second identity
is dual: a functional at vertex 3 determines the other two and
must annihilate the images of Y_x,Y_y,Y_z.

Consider the four-arrow Kronecker algebra, with arrows ordered
e,x,y,z from its source to its sink. Construct I_0=(k,0). Given
I_n=(V_n,W_n;T_e,T_x,T_y,T_z), define

    beta_n:V_n^4 -> W_n,   beta_n=sum_j T_j,
    I_(n+1)=(ker beta_n,V_n; the four projections).     (2)

Every beta_n is surjective. For n>=1 each individual arrow of
I_n is surjective, its combined four-arrow column is injective,
and any three-arrow column is surjective. These facts follow by
induction: to prescribe three coordinates in ker beta_n, solve
for the omitted coordinate using the surjectivity of its T_j.
The initial I_1=(k^4,k) consists of the coordinate projections.

Put a_0=0, a_1=1 and a_(n+2)=4a_(n+1)-a_n. Then

    dim I_n=(a_(n+1),a_n).

Let P_n be the vector-space dual of I_n with source and sink
interchanged. Thus dim P_n=(a_n,a_(n+1)), P_0 is the sink simple,
and P_1 is the source projective. Every arrow of P_n is injective;
the images of any three distinct arrows form a direct sum.

Here are the elementary reflection facts used below. For a
Kronecker module with injective combined column E:U->V^4, take

    F(U,V)=(V,coker E; quotient components).

For a module with surjective combined row beta:U^4->V, take

    G(U,V)=(ker beta,U; kernel components).

These are inverse fully faithful functors between the indicated
full subcategories. A morphism on the two retained spaces extends
uniquely over the kernel or cokernel. In particular

    F(I_(n+1))=I_n,           G(P_(n+1))=P_n.

They show inductively that End(I_n)=End(P_n)=k. Since

    a_(n+1)^2+a_n^2-4a_(n+1)a_n=1,

the hereditary Hom--Ext dimension formula shows that these modules
are rigid and have open orbits. Two different I_n have a nonzero
Hom in one direction, as do two different P_n. For example, apply
F repeatedly to Hom(I_r,I_s), r>s, until its target is I_0;
maps to this source simple are nonzero.

We will also use the following two precise properties:

    Hom(I_n,I_(n+1))=Ext^1(I_n,I_(n+1))=0;             (3)

    P_n^perp=add(P_0,...,P_(n-1))       for n>=1.      (4)

For (3), reflection reduces Hom to Hom(I_0,I_1)=0; the Euler
pairing of the consecutive dimension vectors is zero. To prove
(4), split the sink-simple summand from a module Y, leaving Y'
with surjective combined row. This splitting is possible because
the cokernel of that row is a sum of the projective sink simple.
If Hom(P_n,Y)=0, full faithfulness of G gives
Hom(P_(n-1),G(Y'))=0. Induction and F(P_j)=P_(j+1) give (4),
starting with P_1^perp=add(P_0). The reverse inclusion follows
from the same Hom calculation.

Every nonzero map I_(n+1)->Y with Y in I_n^perp is monic.
For n=0, the column E_Y is injective and a map from I_1 is
determined by a vector at the sink; a nonzero such vector gives
injective components. For n>=1, the epimorphism I_n->I_0 implies
E_Y is injective. Apply F and use induction. Injectivity of the
sink component after applying F, together with the injective
columns, also makes the original source component injective.

Similarly, every nonzero map P_(n-1)->Y with Y in P_n^perp is
monic: by (4) it has zero components to P_j for j<n-1 and scalar
components to copies of P_(n-1). Also

    Hom(P_n,P_(n-1))=Ext^1(P_n,P_(n-1))=0.             (5)

## Every right-hand preinjective leaves an affine upper boundary

Place Q=I_n on vertices 2,3, and put K=I_(n+1)=(V,W;E,Y_x,Y_y,Y_z).
Write v=dim V and w=dim W. Define

               [ c Y_x   b Y_z   a Y_y ]
    M(Y) =     [ a Y_z   c Y_y   b Y_x ],
               [ b Y_y   a Y_x   c Y_z ]

    H=ker M(Y) subset V^3,       Z=ker(Y_x,Y_y,Y_z).

The three-arrow column V->W^3 is surjective. Since a,b,c are
nonzero, even the first column block of M(Y) maps V onto W^3.
Consequently

    dim H=3v-3w,             dim Z=v-3w>0.            (6)

Choose L:H->V with

    (Y_x,Y_y,Y_z)L=E^3|_H.

For each z in Hom_k(H,Z), set

    N_z=(H,V,W),
    (x_1,y_1,z_1)=the three projections H->V,
    e_1=L+z,

and use K at the second stage. The equation defining H is the
three Sklyanin relations; the equation defining L is e-commutation.
Thus every N_z is an A-module.

The minimal projective resolution of B is

    0 -> (A epsilon_3)^3 -> (A epsilon_2)^3
      -> A epsilon_1 -> B -> 0.                      (7)

The first syzygy is generated by x_1,y_1,z_1 and its three
relations are the Sklyanin quadratics. Applying Hom(-,N_z) gives
the complex H->V^3->W^3, with the inclusion and M(Y). Thus
Hom(B,N_z)=Ext^1(B,N_z)=0. Projective resolutions of modules
supported on 2,3 are unchanged by passing from the Kronecker
algebra to A. Equation (3) therefore gives

    Hom_A(B+Q,N_z)=Ext^1_A(B+Q,N_z)=0.                (8)

Let F=(B+Q)^perp. Every nonzero map N_z->X, X in F, has a
nonzero restriction K->X_23: otherwise the injectivity in (1)
forces its first component to vanish too. That restriction is
monic by the property following (4), and the inclusion H->V^3
then makes the first component monic as well.

Every proper quotient of N_z therefore lies in T_A(B,Q).
Moreover, for an embedding N_z->X in F, equation (8) makes its
cokernel belong to F. These are the torsion-free-almost-torsion
conditions for an upper canonical label, as in claims 2 and 4.

A morphism N_z->N_z' restricts to a scalar c on the brick K.
Its first component is then c as well, and the e_1 equation is
c(z-z')=0. Thus the family is a semibrick, indexed by the affine
space of dimension

    (3v-3w)(v-3w)>0,

and every member is an upper label of T_A(B,I_n). This class is
not cocompact, for every n>=0. The first two families have
dimensions (9,4,1) and (33,15,4), with respectively 9 and 99
parameters.

## Every left-hand preprojective also leaves an affine upper boundary

Now place Q=P_n on vertices 1,2, where n>=1, and put K=P_(n-1).
Write dim K=(s,t,0). Let J be the indecomposable injective A-module
at vertex 3. It has dimension (10,4,1), with coordinates dual to
the ten length-two paths and the four arrows into vertex 3.
Its socle is the essential simple S_3, and there is an embedding

    iota:B -> J.

Both J and J/B have surjective first-stage e- and x-arrows. For J
these maps are dual to multiplication on the four arrows into
vertex 3. For J/B, the e-map uses the independent paths
e_2 x_1,e_2 y_1,e_2 z_1, while the x-map uses the independent paths
x_2 x_1,y_2 x_1,z_2 x_1. Independence of the latter follows
immediately from the three Sklyanin relations: a linear combination
supported in this one rightmost-arrow column cannot be a nonzero
combination of the relations, since abc!=0.

The e- and x-images in every P_j are disjoint. Comparing these
two arrows in a morphism consequently gives

    Hom_A(J,P_j)=Hom_A(J/B,P_j)=0       for all j>=0.  (9)

The vanishing of the middle component forces the source component
to vanish, since the e-arrow of P_j is injective. Also
Hom_A(P_j,J)=D(P_j)_3=0 by injectivity at vertex 3.

Formula (4) and (9) put J/B in T_A(Q). Thus for

    F=(B+Q)^perp

one has Hom_A(J,X)=0 for every X in F: any map J->X vanishes
on B and factors through J/B, which is in T_A(Q).

Set

    V=Ext^1_A(B,K),          d=dim V=3t-s.

Here Hom(B,K)=0 by (1). Every second syzygy over A is a sum of
copies of A epsilon_3, because all relations start at vertex 1
and end at vertex 3. Hence Ext^2_A(-,K)=0. Applying Hom(-,K)
to 0->B->J->J/B->0 gives a surjection

    phi:Ext^1_A(J,K) -> V.                            (10)

For every linear section xi:V->Ext^1_A(J,K) of phi, form the
extension with that class:

    0 -> K -> N_xi -> J tensor_k V -> 0.              (11)

The connecting map Hom(B,J tensor V)=V -> Ext^1(B,K)=V is the
identity. Since J is injective, (11) gives
Hom(B,N_xi)=Ext^1(B,N_xi)=0. Equation (5), and the fact that
first extensions between modules supported on 1,2 stay on those
vertices, give Hom(Q,K)=Ext^1(Q,K)=0. As Hom(Q,J)=0 and J is
injective, we conclude

    Hom_A(B+Q,N_xi)=Ext^1_A(B+Q,N_xi)=0.              (12)

We verify the upper-label condition for (11) without assuming
that restriction to vertices 2,3 is a brick. The largest submodule
of N_xi supported on 1,2 is exactly K: J tensor V has no nonzero
submodule with zero vertex-3 space, since its socle is essential.

Let f:N_xi->X be nonzero with X in F. Its restriction to K is
nonzero, since otherwise it would factor through J tensor V,
and Hom(J,X)=0. That restriction is monic: its image is supported
on 1,2, the largest such submodule of X belongs to P_n^perp,
and the assertion following (5) applies. Thus Y=ker f satisfies
Y intersect K=0, and embeds in J tensor V through (11).

Since image f belongs to F, equation (12) and the long exact Hom
sequence give Ext^1_A(Q,Y)=0. Put L=Y_3 subset V. As a submodule
of J tensor V, Y is contained in J tensor L. This follows directly
from the path coordinates: all four outgoing values of its
vertex-2 vectors and all ten path values of its vertex-1 vectors
lie in L. The quotient

    C_Y=(J tensor L)/Y

is supported on 1,2. Applying Hom(Q,-), using Hom(Q,J)=0 and
Ext^1(Q,Y)=0, gives Hom(Q,C_Y)=0. By (4), C_Y is a direct sum
of P_0,...,P_(n-1). Equation (9) contradicts its being a nonzero
quotient of J tensor L. Hence C_Y=0 and Y=J tensor L under its
embedding in J tensor V.

Such a submodule disjoint from K splits the pullback of (11) to
J tensor L. Therefore xi|_L=0. Applying phi gives the inclusion
L->V, because phi xi is the identity. Thus L=0 and Y=0.
Every nonzero map N_xi->F is monic. Equation (12) also keeps
the cokernel of every embedding into F in F. Each N_xi is
therefore an upper canonical label of T_A(B,P_n).

Finally the different sections in (10) give a semibrick. A map
N_xi->N_eta preserves their largest submodules supported on 1,2,
so it restricts to a scalar c on K. Its quotient map is
identity_J tensor h for h in End_k(V), since End(J)=k.
Compatibility of extension classes says

    c xi=eta h.

Applying phi gives h=c identity. If xi!=eta, then c=0; the
remaining possible morphism factors from J tensor V to K and
is zero by (9). For xi=eta the same argument gives precisely
the scalar endomorphisms.

The family of sections is an affine space of dimension
d dim ker(phi). To calculate it, the Euler form of A is

    <u,v>=sum_i u_i v_i-4u_1 v_2-4u_2 v_3+6u_1 v_3.

Using (9), Ext^2_A(-,K)=0 and dim J=(10,4,1), we obtain

    dim Ext^1_A(J,K)=36t-10s,
    dim ker(phi)=33t-9s.

The family thus has dimension (3t-s)(33t-9s)>0 and module
dimension vector

    (10(3t-s)+s, 4(3t-s)+t, 3t-s).

It is an ordinary algebraic family: choose a linear lift of
extension classes to cocycles and split the fixed vertex spaces
in (11). The first family, for Q=P_1 and K=P_0, has module
dimension (30,13,3) and 99 parameters. Consequently T_A(B,P_n)
is not cocompact for every n>=1. The remaining P_0=S_2 is
already the right-hand case I_0.

The modules {B,I_n} and {B,P_n} used above are semibricks by
(1). The wide--torsion identity used in Claim 108 identifies them
as the canonical lower semibricks of their compact classes.
Thus these are exclusions of actual completions retaining B.

## Exhausting the nonsincere canonical labels

Suppose now that T is bicompact and has B as a canonical lower
label. Every other lower label D is Hom-orthogonal to B in both
directions. By (1), its first non-e column is injective and its
last non-e row is surjective. In particular a nonzero such module
cannot have zero middle space.

If D is nonsincere, it is supported on vertices 1,2 or on 2,3.
Claim 100 makes its orbit open. In either support the entire
representation variety is affine space of dimension 4uv.
Since D is a brick, its orbit dimension is u^2+v^2-1, so

    u^2+v^2-4uv=1.                                    (13)

On vertices 2,3 the surjectivity in (1) gives v<=3u. The positive
solutions of (13) satisfying this inequality are precisely
(u,v)=(a_(n+1),a_n). Indeed, when v>0 one has u>3v and u<=4v;
the replacement (u,v)->(v,4v-u) decreases the entries and
eventually reaches (1,0). On vertices 1,2 the injectivity in
(1) gives u<=3v, yielding the transposed solutions instead.

Each such affine representation variety has at most one open
orbit, and the constructed I_n or P_n has that orbit. Therefore
every nonsincere D is one of these modules.

Two different labels on the same side are impossible by the
Kronecker Hom calculation. Labels on opposite sides are also
incompatible: for R supported on 2,3 and L on 1,2,

    Hom_A(R,L)=Hom_k(R_2,L_2),

which is nonzero here. Hence the lower semibrick of T contains
at most one nonsincere label in addition to B.

If all its other labels were nonsincere, its finite canonical
generation would give T=T(B), T(B,I_n), or T(B,P_n). The first
is not cocompact by Claim 108, and the latter two were excluded
above. This proves the existence of an additional sincere label.

For the stronger statement about an arbitrary finite direct sum
Q of nonsincere modules, suppose T=T(B,Q) were bicompact with
label B. Every other canonical lower label D receives a nonzero
map from Q: otherwise it would belong both to T and to
(B+Q)^perp. Some nonsincere summand Q_j maps nontrivially to D.
Its image is a nonzero T-subobject of D and therefore is D.
Here we use the same fact as in the connected-family argument:
a T-subobject of an object of alpha(T) is again in alpha(T),
so simplicity of D there forces equality. Thus D is a quotient
of Q_j and is nonsincere. This contradicts the preceding paragraph.

## Canonical implications

A bicompact completion retaining B must contain an additional
sincere canonical lower label whose underlying C-module is outside
the whole point-filtered category. Arbitrary finite combinations
of nonsincere modules cannot supply the missing generators.

The remaining sincere modules have not been classified, and no
full campaign conjecture is resolved. This is a direct proof;
no algebra computation or data files were used.
