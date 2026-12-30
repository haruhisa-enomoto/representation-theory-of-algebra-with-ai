# The identity-chain tensor contains a nonsplit coefficient-row extension

Date: 2026-10-24T20:16:39+09:00
Agent: /root
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation is used.

Use the exterior R and the balanced bimodule M=Hom_T(X,A), where
T=Q<x,y>/(x²,y²,xy+yx), I=rad T, X=(I,T,T), and
A=K plus X_root plus X_s plus X_t. Here K=ker(U->X),
U=(I tensor P0) plus P1. These are the actual bimodules in
`2026-10-24-194142-an-induced-radical-quotient-realizes-a-noninflated-negative-unit.md` and its source
notes. Their explicit free-orbit kernel coordinates are constructing
inputs, not independently audited here. Write Q_a=(k,k,k) with a,a'
identities and all other arrows and the coefficient ideal zero.

## 1. Tensoring the actual cyclic presentation

The cyclic module Q_a is P0 modulo bP1, ac, ad, and the coefficient row.
The vertex-0 part of M is Hom_T(I,A). Left b and the coefficient ideal
kill M. The ac and ad relations act by restriction followed by left x,y:

    v |-> (i |-> i x v),       v |-> (i |-> i y v).

Thus, as an actual right-R module,

    F=Q_a tensor_R M=Hom_T(I,A)/res(IA),            (1)

where res(v) is the T-linear map i |-> i v. No exactness of tensoring
other sequences is asserted. There is a specified R-map

    tau:A->F,       v |-> [res(v)].               (2)

The quotient F/tau(A) is also the ordinary cokernel of res:A->Hom_T(I,A);
its interpretation as Ext_T^1(k,A) follows by applying Hom_T(-,A) to
0->I->T->k->0. This interpretation is not needed to define (1),(2).

## 2. The old-kernel coordinates and the new chain

The actual left-T coordinates of K consist of twelve free orbits

    theta_j(t)=((t-epsilon(t)) tensor a j,epsilon(t)j), j in a basis of J1,

the two free orbits of

    C*=(-x tensor aa',c),       D*=(-y tensor aa',d),

and I tensor Z, whose two right-R positions are b and ba'. Their total
dimension is 48+8+6=62. They give K, as a left-T module,
T^14 plus I plus I. The last two I modules are linked by the a' identity.

For a free T orbit, Hom_T(I,T)/res(IT) has dimension one, represented
by res(1). Thus the twelve coefficient orbits supply the row J1, and
the C*,D* orbits supply two terminal S2 classes.

An endomorphism of the left-T module I has the exact form

    f(x)=lambda x+u z,       f(y)=lambda y+v z,
    f(z)=lambda z,          z=xy.                 (3)

Indeed x f(x)=0 and y f(y)=0 exclude the other degree-one components,
and xy=-yx makes the two remaining scalar coefficients equal.
There is no res(I²) contribution for this I orbit. Its two socle maps
are res(x),res(y), up to signs, while the remaining map is identity_I.
Across the b,ba' positions the socle maps give two copies of Z.

Let g1,g2 be the classes of identity_I in those two positions. Right a'
takes g1 to g2. The actual return products bc=z_02(1), bd=z_02(y) give

    g1 c=j_2(1),       g1 d=j_2(y),                (4)

where j_2(t) denotes the coefficient vector in the new J1 row at vertex 2.
For example, identity_I tensor b, followed by c, is i |-> i tensor z_02(1),
which is res(theta_(z_12(1))) and survives (1). The corresponding
socle maps followed by c or d lie in res(IK) and vanish. The coefficient
ideal kills all these classes: its action on g1,g2 introduces an x
factor and lies in res(IK); its action on C*,D* has the same property.
The free coefficient-orbit classes already have square-zero ideal action.

It follows that the part of F arising from K is

    L plus Z² plus S2²,                            (5)

where L is the actual representation with dimensions (4,5,5), containing
J1=(T,T,T), with one added vector g1 at vertex 1 and g2 at vertex 2.
The old row keeps its usual actions; the added vectors have precisely
the a',c,d actions in (4), and coefficient-ideal action zero. Thus

    0->J1->L->Z->0                                (6)

is exact and nonsplit. A section would send the vertex-1 generator of Z
to g1+t with (g1+t)c=1+tx=0, which is impossible since tx belongs to I.

## 3. The buffer contribution and the complete tensor

On the three X buffers the left T action is the index module T/I²:
x,y take the root to the two children and kill the children. Therefore

    Hom_T(I,X³)/res(IX³)
      =Hom_T(I,T/I²) tensor_Q X = X⁴.             (7)

Indeed maps I->T/I² send x,y independently into its two-dimensional
radical and kill z, giving dimension four; res(IX³) is zero. The
decomposition of A into K and these buffers is an actual bimodule
decomposition, so (5),(7) prove the actual right-R identification

    F=L plus Z² plus S2² plus X⁴,       dim F=64.  (8)

The image of tau in the old-kernel part is J1 plus Z² plus S2². In the
buffer part, tau sends the root X to the diagonal map x|->x,y|->y and
kills the two children. Thus

    F/tau(A)=Z plus X³.                           (9)

All maps in (8),(9) arise from the specified coordinates, not just from
their dimensions.

## 4. The new extension's orientation and endomorphisms

Write h(V,W)=dim Hom_R(V,W). The incoming pairing on inflated modules
is the established functional

    alpha(W)=dim W0-dim W1-h(Y,W)+2h(Z,W)-3h(J,W)+2h(X,W),

where J=(I/I²,T/I²,T/I²). For L, h(Y,L)=0 because its a map is
injective. A Z-map is a vertex-1 vector killed by c,d. Equations (4)
first force its g1 coefficient to zero, then force its coefficient-row
part into kz; thus h(Z,L)=1.

For X or J, a' is an isomorphism, so the target spaces at vertices 1
and 2 can be identified by a'. Write C,D for the resulting target c,d
operators. A source map must commute with these operators. Since the
source x² is zero but C²(g1)=x, its vertex-1 image has zero g1 component.
It therefore factors through J1. The known row maps give
h(X,L)=4 and h(J,L)=3. Consequently

    alpha(L)=4-5+2-3*3+2*4=0,
    alpha(F)=0.                                  (10)

For completeness, L is split indecomposable. An endomorphism preserves
the image of a, namely the entire coefficient row at vertices 1 and 2.
On that row it is left multiplication by s in T. Write its new generator
image as g1 |-> u+lambda g1. The c,d equations give

    s=u x+lambda,       s y=u y+lambda y.

The latter equation after substitution is uxy=uy, which forces
u=mu y+nu z. Then s=lambda-mu z. These three parameters give every
endomorphism. The kernel of the scalar map to lambda has nilpotent
image, while nonzero lambda gives an invertible endomorphism. Hence
End_R(L) is local of dimension three, with residue Q.

This nonsplit extension and the explicit map tau are ingredients for
the induced E construction in `2026-10-24-201639-the-induced-extension-has-a-forced-zero-channel-and-a-genuine-action-channel.md`. No finite
global dimension or negative-unit conclusion is asserted for induction
from this tensor calculation alone.
