# Adjoining the unused-target core, and exchanging its old cover summand

Date: 2026-10-24T23:26:20+09:00
Agent: /root/field_reductions

The adjunction, specified exchange, and initial Hom formulas were proposed by /root. The actual Hom derivation and exact matrix checks are preserved below.
Status: `proved/agent`, over Q; not independently audited or owner-checked.

The parent proposed adjoining D_x to the W42 generator, then the single
specified exchange J -> D_x if the first adjunction failed. This note
constructs the required Hom maps and proves that their Cartan determinants
are respectively +3 and +15. Both resulting algebras have infinite global
dimension. No further module selection or resolution search is made.

The fixed source, its split basicness, and its incoming operators are
constructing inputs from
[`2026-10-24-222652-a-quotient-chain-extension-supplies-the-missing-source-operators.md`](2026-10-24-222652-a-quotient-chain-extension-supplies-the-missing-source-operators.md).
The actual target decomposition N=D_x+Z+S2^2 is supplied by
[`2026-10-24-224926-an-unused-evaluation-target-splits-from-the-coupled-kernel.md`](2026-10-24-224926-an-unused-evaluation-target-splits-from-the-coupled-kernel.md).
The host and the W42 annihilator are constructed in
[`2026-10-24-222652-the-active-second-chain-host-and-its-corrected-annihilator-pairing.md`](2026-10-24-222652-the-active-second-chain-host-and-its-corrected-annihilator-pairing.md)
and
[`2026-10-24-222652-the-coupled-quotient-chain-repair-retains-both-unit-cartan-pairings.md`](2026-10-24-222652-the-coupled-quotient-chain-repair-retains-both-unit-cartan-pairings.md).
Their proofs are used as inputs, not independently audited here.

## 1. The cyclic module and its actual maps

Use right modules, T=Q<x,y>/(x^2,y^2,xy+yx), and z=xy. The coefficient
ideal of R is denoted J_R; its full regular row module is J1. Keep
J=(I/I^2,T/I^2,T/I^2) distinct from J1.

The eight-dimensional module in question is

    D_x=P1/(xT-row plus kc plus kd), dimvec D_x=(2,3,3).

It is cyclic with generator v at vertex1. Thus a map D_x -> V is
uniquely determined by w in V e1 subject to

    wc=wd=0,  w z_1j(xt)=0 for every allowed j,t.             (1)

These are sufficient because they kill the displayed submodule of P1.
The coefficient row T/xT is isomorphic to xT by bar(t) -> xt. In
these coordinates the extra v,a'v chain has coefficient action
v z_1j(t)=xt. In particular

    End(D_x)=Q[id,epsilon]/(epsilon^2),                       (2)

where epsilon sends v to the z vector of its coefficient row. To see
that these are all endomorphisms, write the possible image at vertex1
as av+bx+cz. Its d product is bz, so b=0; (1) imposes no further
restriction. The radical map kills the whole coefficient row, proving
the relation in (2).

For P0, a prospective image has the form alpha a+beta b+J(t).
The coefficient-x relation in (1) gives alpha=0. The c equation then
gives beta=0 and tx=0, and the d equation gives ty=0. Thus t is a
multiple of z. For P1 the identity coefficient is excluded by the
same coefficient-x relation, and the remaining coefficient vector
again lies in kz. For P2 its vertex1 space is already the regular
coefficient row, and the c,d equations leave kz. Consequently

    h(D_x,P0)=h(D_x,P1)=h(D_x,P2)=1.                         (3)

For Axy, apply the same test to the two P0 rows. The coefficient-x
relations exclude both a terms; the c outputs of the b terms have
independent coefficient-row units, so both b terms vanish. The two
remaining row vectors lie in kz. The terminal relations defining
Axy do not identify coefficient-row vectors. Thus h(D_x,Axy)=2.
The same argument for Z0 leaves one coefficient-socle vector, so
h(D_x,Z0)=1.

The generators of Y and Z at vertex1 are killed by all the relations
in (1), and each gives one map. The targets S0,S2 have zero vertex1
space. In J the c,d equations leave span{x,y} modulo I^2, whereas in
X they leave kz. The resulting inflated-target row is

| Target | P0 | P1 | P2 | Z | Y | Axy | Z0 | S2 | S0 | J | X |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| h(D_x,-) | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 0 | 0 | 2 | 1 |

These are actual cyclic-module calculations, not Euler-form values.

## 2. Maps into the coefficient objects

The old coefficient source has the ordinary summands

    O1=P1+Y^2,
    O2=P1+Axy+Y,
    O3=P1+P0^2+Z0,
    O4=P1+P0^3,
    O5=P1+Axy+Z0,

and U_i=O_i+P2^(b_i), with b=(1,3,3,3,3). Its actual kernel is
K_i^o=ker(O_i -> X_i). The table in Section 1 gives

    h(D_x,O_i)=(3,4,4,4,4),
    h(D_x,U_i)=(4,7,7,7,7).                                 (4)

Every displayed map into an O_i is killed by O_i -> X_i. On the P1,
P0, Axy and Z0 summands its image is coefficient-socle valued, and
the source presentation rho kills that coefficient row. On a Y
summand the only image is its b chain, and X_i b=0. Hence (4) also
gives h(D_x,K_i^o)=h(D_x,O_i), with actual factorization through
K_i^o rather than a numerical subtraction.

Write F_i^N for the enlarged coefficient object. An inflated-source
map lands in its actual annihilator

    ann F_i^N=U_i+K_i^o+N.

The target decomposition N=D_x+Z+S2^2 and (2) give h(D_x,N)=3.
Therefore

    h(D_x,F_i^N)=(10,14,14,14,14).                           (5)

In the fixed order

    P0,P1,P2,F1^N,F2^N,F3^N,F4^N,F5^N,Z,Y,Axy,Z0,S2,S0,J,X

the complete outgoing row into the old sixteen objects is

    b=(1,1,1,10,14,14,14,14,1,1,2,1,0,0,2,1).                (6)

## 3. Incoming maps and the W42 cross map

All maps into an inflated target from F_i^N factor its actual
quotient D_i=O_i+X_i+S2^(b_i). The appended N is in the action
image and supplies no additional incoming parameter. Thus the
ordinary decomposition N=D_x+Z+S2^2 gives the actual column identity

    u_Dx=u_N-H_N[:,Z]-2H_N[:,S2]
        =(2,3,3,6,13,16,17,14,1,0,2,1,2,0,2,2)^tr.           (7)

This can also be read directly: the projective counts are (2,3,3),
h(Z,D_x)=1, h(J,D_x)=h(X,D_x)=2, h(S2,D_x)=2, and the Axy,Z0
counts are 2,1. The five D_i then give (6,13,16,17,14).

It remains to determine the incoming W42 coordinate from D_x. A map
from D_x to W42 lands in V42=ann W42. At vertex1 write its possible
image as

    P(r)+T(s)+lambda g+mu b_Z+nu q_x+omega g_q.

The two displayed full coefficient rows are P and T; the only
coupled product is g_q c=1_T+q_x. Equation (1) first forces omega=0
by the independent q_x terminal component. Then it forces
rx=ry=sx=sy=0, hence r,s in kz. The g term is allowed: its
coefficient-x products are x(xt)=0. The Z and q_x chains are also
allowed. This gives exactly five independent maps:

    h(D_x,W42)=5.                                             (8)

For clarity, the complete incoming W42 column on the sixteen-object
host, followed by (8), is

    w=(9,12,14,30,68,85,91,73,4,0,8,3,13,0,8,10,5)^tr.       (9)

Here the operator dimensions (1,1,3,3,1) are the separate actual
source construction quoted above. The annihilator counts completing
(9) are h(Axy,V42)=8, h(Z0,V42)=3, h(S2,V42)=13, h(S0,V42)=0.
For the first count, each regular row receives a pair r,s satisfying
rx=0, sx+ry=0, sy=0. They have the form
r=bx+dz, s=by+ez, giving three parameters per row. The q_x chain
gives two further parameters. Z0 allows the two regular-row socles
and the q_x chain. The S2 count excludes only the old g' direction
from the fourteen-dimensional terminal space. The injective a map
excludes S0. Combining these counts with D_i gives zero-operator
dimensions (29,67,82,88,72), and hence (9).

## 4. The two exact adjugate calculations

The established sixteen-object matrix H_N has rank15, right kernel

    r=(1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1)^tr,

and adjugate r*l37, where

    l37=(1,-1,0,0,0,0,0,0,2,-1,0,0,0,0,-3,2).

In particular its cofactor (0,0) is 1. The exact enlarged host is

    B=[ H_N  u_Dx ]
      [  b     2  ].

It has dimension9975, rank16 and cofactor (0,0)=1. Its right kernel
is r_plus=(r,0)^tr and its adjugate is r_plus*l_plus, with

    l_plus=(1,0,0,-2,3,-6,4,0,3,0,-3,6,-1,1,-6,4,1).         (10)

The incoming pairing in (9) is l_plus*w=-3. The outgoing W42
pairing is still 1: its only nonzero weights are those of P0,P1,S2,X,
whose actual counts are 9,8,0,8. The new D_x coordinate has weight
zero. Consequently the eighteen-object W42+D_x algebra has

    det C=-(-3)*1=3.                                         (11)

No outgoing W42-to-D_x value or End(W42) value is required: for a
singular host B, its one-object border has determinant
-row*adj(B)*column.

For the parent's specified exchange, delete J (index14) from B,
leaving the ordered sixteen-object host

    P0,P1,P2,F1^N,F2^N,F3^N,F4^N,F5^N,Z,Y,Axy,Z0,S2,S0,X,D_x.

This matrix has dimension9675, rank15 and cofactor (0,0)=3. Its
primitive right kernel is r_plus with the J coordinate deleted. Its
primitive left kernel is

    l_exchange=(1,0,0,-2,3,-6,4,0,3,0,-3,6,-1,1,0,-1).        (12)

Its full adjugate is 3*r_exchange*l_exchange. The W42 column with
J deleted pairs with (12) to -5, and its outgoing pairing remains1
because the deleted J coordinate already had zero right-kernel
weight. Hence the seventeen-object exchanged algebra has

    det C=-3*(-5)*1=15.                                      (13)

The exact integer checks, including the full adjugate identities,
are reproducible with
[`dx-adjunction-arithmetic.py`](../../../experiments/cartan-determinant-counterexample/evaluation_target_repairs_arithmetic.py), and
their output is
[`dx-adjunction-arithmetic.json`](../../../results/cartan-determinant-counterexample/2026-10-24-evaluation-target-repairs-arithmetic.md).
This uses SymPy only for scalar matrices whose Hom entries have
the constructions above; no algebra or module oracle is replaced.

## 5. Scope and conclusion

D_x is a new split indecomposable by (2). Its nonzero coefficient
action distinguishes it from the only same-dimensional inflated
old summand J. Its dimension and inflation distinguish it from the
other retained objects. The already constructed old objects and
W42 remain pairwise nonisomorphic split indecomposables. Thus (11)
and (13) are actual basic Cartan determinants, not determinants of
redundant generator lists.

Finite global dimension makes the projective-resolution Euler matrix
an integral inverse of the Cartan matrix. In particular the Cartan
determinant must be a unit in Z. Equations (11) and (13) therefore
prove infinite global dimension for both specified operations. They
do absorb the represented D_x obstruction, but neither preserves the
negative unit determinant. No further kernel work or claim about
other replacements follows from this calculation.
