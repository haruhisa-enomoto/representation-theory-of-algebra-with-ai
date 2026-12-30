# A nonsplit A2 attachment and its complete forward seeds

Date: 2026-10-10T06:01:19+09:00
Agent: /root (recording; constructing provenance retained below)
Constructing agent: /root/adjoint_construction.
Status: proved/agent; not independently audited or owner-checked.
The finite42 benchmark computation is /root's separate constructive work.
No computation is used in the arguments below.

## 1. Ordinary input and the actual return

Let A and B0 be finite-dimensional split algebras of finite global
dimension. Work with left modules, and write Dk for vector-space duality.
Let L0,M0 be ordinary (B0,A)-bimodules and let g:M0→L0 be an actual
bimodule map. Every tensor below is derived unless stated otherwise.

Let H=k(0→1), with paper-left convention: its arrow is e1 a e0.
Thus the left source projective is P0=(k→k,id), and S1=(0→k).
Set

    B=B0⊗H,           L_T=L0⊗S1,
    M=M0⊗S1,          T=L0⊗P0,
    phi=g⊗(S1→P0):M→T.

The inclusion L_T→T is the nonsplit source-projective inclusion;
it is not the direct-summand inclusion used in line universality.
Use these data in the ordinary triangular encoder:

    D=[[A,0],[M,B]],       N=(A,T,phi),       L=(0,L_T)⊂N,
    C=[[A,0],[N,D]],       I=[[0,0],[L,0]],   E=C/I,
    R=End_(T(C))(T(C)⊕DkE).

All modules and algebras in this display are ordinary. The diagonal
blocks A,B0 have finite global dimension, so B,D,C,E do also: successively
apply the finite-global-dimension theorem for finite triangular algebras.
This includes E, whose off-diagonal composition is allowed to be zero.

Put U0=DkL0⊗_(B0)−. The actual encoder calculation, with its evaluation
map retained, gives

    K=DkL_T⊗_B Cone(phi)[1] ≅ U0 M0[2].                 (1)

Indeed DkS1⊗_H P0=0 and DkS1⊗_H S1=k. Applying the tensor to the
actual cone triangle therefore gives (1). The isomorphism is an
enhanced bimodule isomorphism. The map g does not change K, but does
change the complete ordinary seeds.

For a=dim A, b=dim B0, l=dim L0, m=dim M0,

    dim C=3a+3b+m+2l,
    dim E=3a+3b+m+l,
    dim R=15a+15b+5m+7l.                              (2)

The last equality is 2 dim C+3 dim E. In particular a=b=l=m=1
gives dimensions C9,E8,R42.

## 2. Four blocks and the quotient resolution

Order C's blocks as A1,A2,0,1, where 0 and 1 are the H vertices.
Then

    C=[[ A,  0,  0,  0],
       [ A,  A,  0,  0],
       [ L0, 0, B0,  0],
       [ L0,M0, B0, B0]].                            (3)

The two composites into entry (1,A1) are respectively the identity
on L0, through block0, and g, through blockA2. The ideal I consists
of this single entry L0. Consequently E has the same entries except
that (1,A1) is zero, and both these composites are zero in E.

Let P_v=e_v C be the right block projectives. The right bottom
quotient B0 has the relative resolution

    0→M0⊗_A P_A1
      →(M0⊗_A P_A2)⊕P_0
      →P_1→B0→0.                                    (4)

The first map is (-Id,g), with g landing in the L0 entry of P_0;
the second map is actual path multiplication. The kernel is exactly
the graph of g. When M0 is not right A-projective, resolve it over
A in (4); the resulting total complex computes the stated derived
tensor. Thus (4) is not an assertion of termwise projectivity for
an arbitrary ordinary M0.

Let J:Perf(A)→Perf(C) be top inflation. The pure-off-diagonal return is

    Q=DkI⊗_C−=J U0 b1,

where b1 is the derived bottom quotient computed by (4). In particular
QJ=JK.

## 3. All lower common-injective seeds

Use the full mirror base Bmir=[[C,0],[DkE,E]]. Its actual return is
F=J_C a_C nu_Bmir. The complete right seed is

    W=a_C nu_Bmir²(Bmir f_E),
    id(R_R)<∞ iff Q^n W=0 for some n.                  (5)

For the A2,0,1 blocks of E, the right E-injective is also a right
C-injective. Their individual complete seeds are therefore
W_v=nu_C(Ce_v). We compute their first Q-images, retaining their
right block actions.

For v=A2 the image is zero. Equivalently it is
DkL_T⊗_B T⊗_A DkA[1]=0. This is the copied-block seed that survived
in the split-inclusion encoder; the nonsplit inclusion removes it.

For v=0, the components of W_0 are

    (DkL0, 0, DkB0, 0).

Resolution (4) gives

    QW_0 = J U0 Cone(v_g)[1],
    v_g:M0⊗_A DkL0 --g⊗1--> L0⊗_A DkL0
                           --evaluation-->DkB0.       (6)

For v=1 the components of W_1 are

    (DkL0,DkM0,DkB0,DkB0).

The four structure maps are Dkg, the two evaluations, and the
identity between the B0 components. Resolution (4) gives the complex

    M0⊗DkL0 → (M0⊗DkM0)⊕DkB0 → DkB0

in degrees -2,-1,0. Its maps are (-1⊗Dkg,v_g) and (ev_M0,Id).
Cancelling the displayed identity summand leaves
M0⊗Cone(Dkg)[1]. Since Cone(Dkg)=DkCone(g)[1], this proves

    QW_1 = J K DkCone(g).                              (7)

The evaluation identity ev_M0(1⊗Dkg)=v_g ensures that these are
actual complexes and cancellations, not calculations of classes.

## 4. The remaining upper E-injective seed

The upper-A1 seed in (5) must also be retained. It has the exact
simplification

    W_A1 = J E_L,
    E_L=Cone(DkL0⊗_(B0) L0 --evaluation-->DkA).         (8)

Here is a derivation which tracks the realization correction. Write
X=Ee_A1. The ordinary quotient sequence gives a triangle

    Ce_1⊗_(B0)L0 → Ce_A1 → X.

Tensoring with DkE gives a canonical section of the evaluation
DkE⊗_C X→DkE e_A1. The first displayed map acts by I and is zero
on DkE. Its evaluation cone is consequently

    (DkE e_1⊗_(B0)L0)[2].

The general complete-seed triangle from (5) is therefore

    nu_C X → W_A1 → (DkE e_1⊗_(B0)L0)[2].             (9)

As a left C-module, DkE e_1 is the submodule of DkC e_1 obtained
by deleting its A1 component DkL0. There is an exact sequence

    0→DkE e_1→DkC e_1→J(DkL0)→0.

Meanwhile nu_C X is the cone of
DkC e_1⊗L0→DkC e_A1=J(DkA). Its restriction to the preceding
submodule is zero, and its quotient map is exactly the evaluation
DkL0⊗L0→DkA. In the standard projective-cone model for (9), its
connecting map is the inclusion of that submodule shifted by one.
Cancelling it leaves the quotient cone (8). This describes the
actual map: it is not a Serre-image replacement of an arbitrary seed.

## 5. Complete criterion and the finite42 benchmark

Combining (5)--(8), the following criterion is equivalent to finite
right regular injective dimension, with a common finite exponent:

    K^n E_L=0,
    K^n U0 Cone(v_g)=0,
    K^n DkCone(g)=0.                                  (10)

The final expression is equivalent to mortality of K DkCone(g),
because an extra first power does not change mortality. These are
families of columns over A and B0, not single dimension vectors.
All finitely many columns are retained. The harmless shifts in
(6) do not affect the test.

For A=B0=k, L0=M0=k and g=Id, every cone in (10) is zero. Thus
the ordinary42-dimensional mirror has finite right regular injective
dimension over every field. Its return K=k[2] is nonnilpotent and
an equivalence. The bounded-kernel transfer through Q and then F
gives bounded mortal filtrations for F and F^R. The actual
adjunction stabilization lemma therefore gives finite left regular
injective dimension as well.

This supplies an all-field finite-both benchmark. /root's separate
[constructive F5 calculation](../../../results/gorenstein-symmetry-counterexample/diamond42-qpa.md)
computes both regular dimensions exactly4;
the argument here asserts finiteness, not an all-field value4.

More generally, A=B0, L0=M0=A and g=Id gives K=DkA[2]. All three
cones in (10) vanish by the actual regular-module evaluations, and
K is a Serre equivalence followed by suspension. The same reasoning
gives two finite regular dimensions for this ordinary42 dim(A)
family (under the split finite-global-dimension hypotheses above).

## 6. Necessary data for a selector input

Let U_M=DkM0⊗_(B0)−. The last test in (10) says that the actual
dual map Dkg:U0→U_M becomes an isomorphism after a common K power.
The first says the evaluation U0 L0→DkA does likewise. The middle
test retains the other evaluation and cannot be replaced by these
two statements without another argument.

For g=0 the middle cone has U0(DkB0) as a summand. This generates
the thick image of U0. Its mortality forces K^n U0=0 and then
K^(n+1)=0. Thus a nonnilpotent finite-right example requires an
actual nonzero g and the cancellations in (10).

The previous line construction can factor a prescribed finite
kernel P[s] as U0 M0[2]. It does not supply this additional g.
For B0=A⊗Lambda and L0=A⊗DkS0, such a map is an actual endpoint
chain map from the encoded complex W to A. If the suspension
makes vertex0 zero, g is necessarily zero. Universality of the
shifted factorization therefore does not prove the tests in (10).

For P=P1, every shift has failed intrinsic eventual unit by the
[actual unit obstruction](2026-10-10-055129-shifted-kernel-realization-and-complete-seed-obstructions.md). Fully faithful nested realization transfers that
failure to the left regular test. A finite-right P1 example would
thus refute GSC, but no g satisfying (10) is supplied here. The
new ordinary attachment removes one compulsory seed and gives
the exact remaining three tests; it is not a counterexample.

## Canonical implications

The nonsplit ordinary attachment removes the copied-A generator seed
while retaining a nonnilpotent prescribed return. All four ordinary
blocks have been included, leaving exactly the three residual tests in
(10). The42-dimensional example has two finite sides over every field,
and both dimensions are computed as4 over F5. A selector input still
needs an actual endpoint map satisfying all three residual conditions.
