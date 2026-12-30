# Extremal upper tails split into injectives

Date: 2026-09-23T07:47:48+09:00
Agent: /root
Status: proved/agent

## Statement

Use either localized algebra A^+ or A^± over C and all notation of the
[section-space description](2026-09-23-074148-upper-labels-as-sections-over-three-vertex-tails.md).
In particular U satisfies Hom(B,U)=Ext^1(B,U)=0, L is its restriction
to vertices 2,3,4, W=ker X_2 intersect ker Y_2 intersect ker Z_2,
w=dim W, and s=rank(E_2|W). The preceding note proves

    dim L_2>=w+3s.

**Proposition.** Suppose U is a brick, s>0, and equality holds in this
bound. Then, as a C-module,

    L = I_3^s direct-sum S_2^(w-s),                        (1)

where I_3 is the C-injective of dimension (4,1,0) on vertices 2,3,4.
The A-orbit of U is not open.

Therefore any canonical upper label receiving the proper tail of B
in a bicompact pair satisfies the strict bound

    dim U_2 >= w+3s+1 >= 5.                               (2)

This closes the entire equality stratum, for all w and s. It does not
classify tails with positive excess over the bound or settle a full
campaign target.

## Equality determines the images of the middle arrows

Choose W' complementing ker(E_2|W) in W, and use the linearly varying
vectors a_z,b_z,c_z for z in W' constructed in the previous note.
Their defining identities are

    X_2 a_z=E_2 z,       Y_2 a_z=Z_2 a_z=0,
    X_2 b_z=0,          Y_2 b_z=Z_2 b_z=E_2 z,
    X_2 c_z=0,          Y_2 c_z=E_2 b_z,
                        Z_2 c_z=E_2(b_z+z).                (3)

The proof of the bound shows that W and the three displayed
s-dimensional subspaces have direct sum. Under equality they span
all of L_2. It follows at once that

    im X_2=E_2 W.                                         (4)

Every positive last arrow kills E_2 W: for example
X_3 E_2 z=E_3 X_2 z=0 for z in W, and likewise for Y_3,Z_3.

For each z in W', the triple (a_z,0,0) belongs to
H=Hom_C(K,L). Indeed, its inverse-relation conditions vanish, and
the two cubic conditions vanish because Y_2 a_z=0 and the positive
last arrows kill X_2 a_z=E_2 z. Applying equation (10) of the
section-space note to this triple yields

    E_2 a_z in im X_2=E_2 W.

Consequently

    E_3 E_2 z = E_3 X_2 a_z = X_3 E_2 a_z = 0.             (5)

This proves E_3 E_2 W=0, since E_2 W=E_2 W'. All four last
arrows now kill E_2 W, including E_3.

All composites of two successive positive arrows vanish on L_2.
For X_2 this follows from (4). For Y_2 and Z_2 use the spanning
vectors in (3). The only additional vectors to check are E_2 b_z;
commutation gives

    X_3 E_2 b_z=E_3 X_2 b_z=0,
    Y_3 E_2 b_z=E_3 Y_2 b_z=E_3 E_2 z=0,
    Z_3 E_2 b_z=E_3 Z_2 b_z=E_3 E_2 z=0.

It follows that (a,0,0) belongs to H for every a in L_2: both
cubic conditions vanish, as do the inverse-relation conditions.
The first commutation equation for its section therefore gives

    E_2(L_2) subset im X_2=E_2 W.                          (6)

Equations (3) and (6) show that all four arrows from vertex 2 have
image in E_2 W. Every arrow leaving this image at vertex 3 is zero
by (5) and the earlier positive-arrow calculation.

## The tail decomposition and the orbit obstruction

Thus L splits as a module supported on (L_2,E_2 W,0) plus a
module with zero vertex-2 space. The same is a direct decomposition
of U: its first arrows all land in L_2, and the complementary tail
has no vertex-2 space. Since U is a brick and the first summand
is nonzero, the complementary summand must vanish. Hence

    L_3=E_2 W,       L_4=0.

The combined map

    L_2 -> (E_2 W)^4,       a |-> (E_2 a,X_2 a,Y_2 a,Z_2 a)

has kernel W intersect ker E_2, of dimension w-s. Under equality
its rank is (w+3s)-(w-s)=4s, the dimension of its target. Splitting
that kernel identifies the remaining maps with four coordinate
projections. This proves (1).

Put u=w-s>=0. The Hom dimensions of these two injectives give

    r=dim End_C(L)=s^2+u^2+4su,
    h=dim Hom_C(K,L)=11s+3u for A^+,
                       =10s+3u for A^±,
    w=s+u.                                                (7)

For the h values, Hom(-,I_3) and Hom(-,S_2) are the duals of
the vertex-3 and vertex-2 spaces. The latter space of K has
dimension 3. There are 16 length-two paths from 1 to 3 and four
independent quadratic relations for A^+, or five for A^±.
Removing the one-dimensional quotient B_3 leaves dim K_3=11 or 10.
Thus (7) follows directly from the presentations. The cross Hom
dimensions between I_3 and S_2 are 4 and 0.

The affine section space has dimension hw, whereas a brick orbit
under Aut_C(L) has dimension r-1. Here

    hw-(r-1)=10s^2+10su+2u^2+1       for A^+,
             =9s^2+9su+2u^2+1       for A^±.

These quantities are positive. No such U has an open A-orbit,
by the section-space argument. The preceding note already rules
out open receipt when s=0, so (2) follows for a canonical upper
label receiving V. The explicit small families in that note realize
w=s=1 and the equality case, but every one is non-open.

## Canonical implications

For the unrestricted localized construction, the surviving receiving
upper labels have a tail with strictly positive excess
dim L_2-w-3s. Equality forces an injective tail and is now excluded
in every multiplicity, rather than only at one small dimension.
Neither the section-space equality r=1+hw nor the remaining positive
excess cases are shown impossible. No full conjecture is resolved.
