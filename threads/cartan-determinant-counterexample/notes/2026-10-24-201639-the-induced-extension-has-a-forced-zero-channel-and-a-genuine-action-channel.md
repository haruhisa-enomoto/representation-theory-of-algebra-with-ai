# The induced extension has one forced-zero channel and one genuine action channel

Date: 2026-10-24T20:16:39+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or search is used.

Use the actual inflated extension E of `/root/field_reductions` in
`2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md` and the
balanced B=R semidirect M, M=Hom_T(X,A), from the canonical source.
The parent proposed inducing E and supplied the initial Q_a tensor
formula. This note derives the full tensor presentation and its actual
channel maps. The parent's separate `2026-10-24-201639-the-identity-chain-tensor-contains-a-nonsplit-coefficient-row-extension.md` constructs
the right-R decomposition of Q_a tensor M; its L notation is used only
where explicitly attributed below.

## 1. The extension presentation

Put Q=Q_a=(k,k,k), with a,a' identities and all other radical actions zero.
Let R0=rad P0. The actual cover P1_p plus P1_q -> R0 has kernel
J1 plus S2_c plus S2_d, embedded by

    j |-> (-xj,j),
    c |-> (-z_12(1),c),
    d |-> (-z_12(y),d).

The extension E is its pushout along

    J1 -> Q_h1 by coefficient augmentation,
    S2_c -> Q_h2 by its terminal inclusion,
    S2_d -> 0.

Thus E has generators p,q at vertex 1 and h2 at vertex 0, with

    q z_1j(t)=p z_1j(xt)+epsilon(t)h1_j,
    q c=p z_12(1)+h2_2,
    q d=p z_12(y).

All of these are actual module relations, and h1 spans the first
Q submodule of E.

## 2. The identity-chain tensor and restriction map

As left-T modules, X=I plus T plus T. The generator presentation of Q
therefore gives the actual right-R module

    F=Q tensor_R M
     =Hom_T(I,A)/{ i |-> i x v+i y w : v,w in A }.              (1)

Indeed e0M=Hom_T(I,A). The b and coefficient-ideal relations act as zero
on M. The ac and ad relations give exactly the two displayed families.
Define the R-linear restriction map

    tau:A->F,      v |-> [i |-> i v].             (2)

It is the tensor map induced by the terminal inclusion S2->Q, because
S2 tensor M=e2M=A and the path aa' restricts the corresponding free-T
map to I.

The actual left-T decomposition is

    A=T^14 plus I plus I plus (T/I^2)^11.

For a target block T, I or T/I^2, respectively, the Hom dimensions in
(1) are 3,3,4; the dimensions of the denominator are 2,0,0. Thus the
F dimensions per block are 1,3,4, and

    dim F=14+2*3+11*4=64.

These are elementary calculations in the displayed exterior basis,
not an assumption of exactness after tensoring a different sequence.

## 3. The full induced tensor and the forced vanishing of h1

Tensor the pushout presentation of E with M. Every coefficient-ideal
entry of the kernel inclusion has zero tensor map, since X Jc=0.
Moreover J1->Q_h1 is an epimorphism, so its tensor map is onto F_h1.
Consequently the entire h1 tensor image is killed. This is a forced
relation in E tensor M, not a choice of quotient.

On the two simple kernel components, the remaining tensor relations are

    q(xv)=tau(v) in the h2 image,
    q(yv)=0,                         v in A.

Hence there is an actual right-R presentation

    E tensor_R M = A_p direct_sum C,
    C=(A_q direct_sum F_h2) /
       span{(xv,-tau(v)),(yv,0):v in A}.           (3)

The map F_h2->C is the genuine h2 evaluation action. Thus the induced
ordinary B-module is

    E tensor_R B = E direct_sum (A_p plus C)

as an R-module, with its canonical evaluation action. Formula (3)
retains the interaction between q c and h2; replacing it by a direct
sum of independent images would lose a defining relation.

## 4. The exact surviving h2 image

The kernel of F->C is

    {tau(v): x v belongs to y A}.                 (4)

This follows directly by collecting the two types of relations in (3).
It can be calculated on the three left-T block types.

For A=T, condition xv in yT forces epsilon(v)=0. The class tau(v) in
F then vanishes. The resulting C block has dimension two, represented
by q1 and tau(1)=qx; qy=qz=0.

For A=I, the denominator of (1) is zero. The maps tau(x),tau(y) are
the two socle endomorphisms of I and are independent, while tau(z)=0.
Here xI=yI=kz, so (4) is their two-dimensional span. The resulting
C block has dimension three: qx,qy, and the class of id_I in F.

For A=T/I^2, condition xv in yA again forces epsilon(v)=0, and
then tau(v)=0. The resulting C block has dimension five: q1 and the
four-dimensional F block, with qy=0 and qx=tau(1).

The two I blocks in A are the actual subquotient I tensor Z in the
old kernel. Their two socle endomorphisms form the separate right-R
summand Z^2 in F. The free-T and buffer blocks contribute no kernel.
Therefore (4) is exactly that Z^2, not a subspace in the nonsplit L
summand of the parent's F decomposition. In particular

    dim C=14*2+2*3+11*5=89,
    dim(E tensor M)=95+89=184,
    dim(E tensor B)=24+184=208.

There is an actual exact sequence

    0 -> F/Z^2 -> C -> A/IA -> 0.                 (5)

The last map forgets F and reduces the q component modulo IA. Its
kernel is precisely the image of F, because q(xv)=tau(v) and q(yv)=0.
Thus h2 acts with image dimension 60. With the parent's separately
constructed decomposition

    F=L plus Z^2 plus S2^2 plus X^4,

this surviving image is L plus S2^2 plus X^4. In particular the terminal
z line inside L survives in C; it is not in the killed Z^2.

## 5. A controlled top-only quotient and its determinant obstruction

Killing A_p and the whole q-A image in (3) leaves

    F/tau(A)=S0 tensor_R M=Ext_T^1(k,A).           (6)

The Ext identity is the Hom cokernel for 0->I->T->k->0.
It also identifies the actual right-R structure. The free-T part of
K_old is an R-submodule and has zero Ext^1 from k. Its quotient is
I tensor Z, whose Ext^1 is Z. The buffer part is
(T/I^2) tensor X, whose Ext^1 is three copies of X. Therefore

    F/tau(A)=Z plus X^3.

Taking the buffer quotient X^3 in (6) gives an actual B-module

    E_top=E direct_sum X^3

whose action factors through the h2-top epimorphism eta0:E->S0.
It acts nontrivially on Q_h2, but only on its vertex-0 top. This is a
specific quotient of the induced tensor, not an arbitrary new action.

Its orientation is (0,1), so its adjunction has determinant zero.
Here is the map-level reason. A map F_i->E_top induces an operator
X_i->S0. Evaluations supported on a vertex-1 free-T summand of X span
all A_i, whereas S0 acts as zero on those evaluations. Hence the image
map A_i->X^3 must vanish. The nonzero buffer Ext evaluations then force
the operator X_i->S0 to vanish as well. Thus every incoming map lands
in the annihilator

    ker(eta0) plus X^3.

The inflated kernel ker(eta0) has dimension vector (5,8,10). Its Hom
counts from Y,Z,J,X are 0,3,5,6: the map eta0 removes the h2 vertex-0
generator, while Z,J,X maps have zero h2-top component. The actual alpha
formula gives

    alpha(ker eta0)=5-8+2*3-3*5+2*6=0.

Since X belongs to G16, alpha(E_top)=0. Its M-quotient is E, so
beta(E_top)=beta(E)=1. No resolution calculation is needed for this
nonunit gate.

## 6. Scope and the separate return obstruction

The full tensor (3) does give genuine new action on h2. It cannot give
any action on h1, because that entire tensor component is zero already
in E tensor M. During this construction, `/root/graded_realization`
derived a separate kernel theorem for every R-split action quotient
E direct_sum N: the h1 copy of Q gives an actual return. That proof is
not independently audited here and is not replaced by the dimension
calculations above. In particular this note supplies no reason to
continue quotient searches inside that closed R-split class.

A right-R-nonsplit extension with nonzero restriction over Q_h1 changes
that premise. Constructing such an extension, together with a compatible
B action and its Cartan orientation, is a separate remaining operation.
