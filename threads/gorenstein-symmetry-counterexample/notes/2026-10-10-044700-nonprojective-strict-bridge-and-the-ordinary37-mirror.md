# A nonprojective bridge with a strict intermediate submodule

Date: 2026-10-10T04:47:00+09:00
Agent: /root/adjoint_construction.
Status: proved/agent; not independently audited or owner-checked.
No QPA computation. The complete mirror criterion is canonical claim20;
the unsigned graded-Kronecker orthogonality criterion is claim52.

## 1. The changed bridge

Use the [ordinary10 model](2026-10-10-033641-ordinary10-local40-and-mixed-degree-coefficient.md) and [nonzero ideal-pairing formula](2026-10-10-043531-nilpotent-ideal-couplings-and-complete-mirror-symmetry.md).
Use the traversal-order presentation of A=A10:

    a1,a2:U→V, b1,b2:V→U, b_j a_i=0.

Put I0=Ae_UA. Its left and right modules are the respective
U-projectives plus S_U²; each is a generator of the corresponding
perfect category. In particular Q0=DI0⊗_A^L− and its right adjoint
are conservative.

Define a right A-module N by

    N_U=k u, N_V=k v1⊕k v2,
    b1(v1)=u, b1(v2)=0,
    b2(v1)=0, b2(v2)=u,
    a1=a2=0.

Its endomorphisms are scalars: the two independent b maps force the
V-endomorphism to equal the U scalar on both coordinates. It is
nonprojective, since its dimension vector (1,2) is neither of the
projective dimension vectors (5,2),(2,1), nor a nonnegative sum.

Here NI0=k u, while Ann_N(I0)=0. Indeed e_U detects every nonzero
U-vector, and the joint map (b1,b2):N_V→N_U² is injective.
Choose

    L=k u⊕k v1.

This is a right submodule and

    0≠NI0 ⊊ L ⊊ N.

Define the ordinary algebras and ideal

    C=[[A,0],[N,k]],
    I=[[I0,0],[L,0]],
    E=C/I=[[k,0],[k,k]].

They have finite global dimension; dim C=14 and dim E=3.
The quotient-injective mirror

    R=End_(T(C))(T(C)⊕DE)

has dimension 2·14+3·3=37. This is different from the projective-bridge
37-dimensional mirror: N is nonprojective and L strictly contains NI0.

## 2. Directional generation

For left modules let J be top inflation and f the new vertex.
The U column of I is Ce_U, because I0 e_U=Ae_U and L e_U=N e_U.
Its V column is J(S_U²)⊕Cf: I0 e_V=S_U² and the structure map
N⊗_A I0 e_V→L e_V is zero since a1,a2 act as zero on N.
Thus I contains Ce_U, J S_U, and Cf as summands.

The top-inflation triangle supplies J(Ae_U) from Ce_U and Cf.
The resolution

    0→(Ae_V)²→Ae_U→S_U→0

then supplies J(Ae_V). Consequently I generates Perf(C) on the left.
On the right I f=0, so it does not generate. The return

    Q=DI⊗_C^L−

is therefore conservative: D(QX)=RHom_C(X,I).

## 3. The actual nonzero pairing

Let H=DL, a left A-module of dimension vector (1,1), with
b1:U→V the identity, b2=0, and a1=a2=0. In the left decomposition

    DI0=I_U⊕S_U²,       I_U=D(e_U A),

the actual return on top inflation is QJ=JK, where

    K=cone(DL⊗_k N --t--> DI0)⊗_A^L−,
    t(φ⊗n)(i)=φ(ni).

This pairing has rank3. Its columns indexed by u,v1,v2 are:

- u: the quotient H→S_U followed by the socle inclusion S_U→I_U;
- v1: the quotient H→S_U onto the first displayed S_U summand;
- v2: the quotient H→S_U onto the second displayed S_U summand.

All three columns are nonzero. Thus the old annihilator-column
argument is unavailable. The description follows directly from
u e_U=u, v1 b1=u, v2 b2=u, with all other relevant products zero.

Set B0=cone(H→S_U→I_U). Since ker(H→S_U)=S_V, the underlying
LEFT A-complex of the kernel K is

    B0⊕S_V[1]².                                               (1)

This is only a left-complex decomposition; no bimodule splitting
or functor decomposition is asserted.

## 4. The actual right adjoint is conservative

The full exceptional pair (S_U,Ae_V) has two degree0 and two degree1
forward arrows, and no reverse arrows. For T define its unsigned
vertex vector by

    c(T)=(dim H*RHom(S_U,T), dim H*RHom(Ae_V,T)).

For any T,Y, the diagonal resolution of this graded Kronecker model
shows that RHom(T,Y)=0 implies

    (c_X−4c_Y)y_X+c_Y y_Y=0,                                  (2)

where y is the unsigned vertex vector of Y. This is an actual
orthogonality necessity; it uses total cohomology dimensions,
not Euler classes.

The S_U resolution gives

    RHom(S_U,S_V)=k²[-1],   RHom(Ae_V,S_V)=k,

so c(S_V)=(2,1). Next RHom(S_U,H)=k[-1] and
RHom(S_U,I_U)=k. Their induced map is zero in D(k), hence
RHom(S_U,B0)=k². Also RHom(Ae_V,H)=k and
RHom(Ae_V,I_U)=k²; this map is zero because H→I_U has image S_U
and therefore zero V component. Hence

    c(B0)=(2,3).

If RHom(K,Y)=0, (1) gives orthogonality to both S_V and B0.
Equation (2) first gives y_Y=2y_X and then 3y_Y=10y_X.
Thus y_X=y_Y=0. The exceptional pair generates, so Y=0.
The actual right adjoint K^R is conservative.

This does not identify thick(K) with Perf(A) merely from the
absence of a right orthogonal; it proves exactly the conservativity
needed for the iterated adjoint.

## 5. Both complete regular tests fail

As a left C-module DI=J D(I0⊕L), and I0 is a right A-generator.
Thus ker Q^R=ker J^R. Taking adjoints of QJ=JK and using the
conservativity just proved yields

    ker((Q^R)^n)=ker J^R,       n≥1.

Let B=[[C,0],[DE,E]] be the complete mirror base. With top
restriction a_C and inflation J_C,

    F=J_C a_C ν_B,
    F^h=J_C Q^(h−1)a_Cν_B,
    (F^R)^h=ν_B^-1 J_C (Q^R)^(h−1) J_C^R.

Consequently the mortal filtration of F stabilizes at1 and that
of F^R by2. The actual bounded-mortality adjunction lemma therefore
makes the complete eventual counit and unit tests equivalent:
if one holds, its triangle-identity defect lies in the stabilized
mortal category, which the corresponding adjoint power kills.
This is the whole mirror test, rather than a symmetry inference
from compressed K alone.

The summand S_f of the right E-injective generator DE is also
the right C-injective D(Cf). For its bottom B-projective Bf0,
the actual evaluation DE⊗_C Cf→D(f0E) is an isomorphism.
Its corrected right seed is exactly

    W0=a_Cν_B²(Bf0)=ν_C(Cf)≠0.

Since Q is conservative, W0 survives every Q power. Hence
id(R_R)=∞. Equivalence of the full tests gives id({}_R R)=∞ too.
The opposite seed remains the corrected object

    Z=J_C^Rν_B^-1(Bf_E)=ν_C a_Cν_B^-2(Bf_E);

the conclusion is that no Q^R power kills it, not that it can be
replaced by an uncorrected bottom object.

This closes the specified nonprojective, annihilator-free,
strict-intermediate-submodule construction over every field.
It is not a theorem for arbitrary N,L or for a nonsemisimple
lower diagonal algebra.
