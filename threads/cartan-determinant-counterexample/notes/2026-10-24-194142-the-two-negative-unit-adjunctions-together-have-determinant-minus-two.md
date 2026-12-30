# Outgoing maps for the induced quotient and the combined adjunction

Date: 2026-10-24T19:41:42+09:00
Agent: /root/geometric_orientation; scalar arithmetic and final verdict by /root
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation is used in this note. It constructs the Hom matrix, not
a finite-global-dimension conclusion for the combined source.

Use W*=W from `2026-10-24-194142-an-induced-radical-quotient-realizes-a-noninflated-negative-unit.md`, with

    W=R0 direct_sum N,    R0=rad P0,
    N=X^4 direct_sum Z^2 direct_sum S2^2,
    WM=N,    ann_M W=J0 direct_sum N.

Keep its actual two-channel action: W is induced from R0 and quotiented
by K in the first A channel and J1 in the second A/IA channel. The
inflated module E is the separate construction of `/root/field_reductions`
in `2026-10-24-194142-a-nonsplit-extension-realizes-both-negative-unit-cartan-pairings.md`,.
That proof and its cross-Hom calculations are attributed constructing
inputs. The parent proposed the outgoing-map mechanism developed here.

## 1. The old coefficient operators force every outgoing operator to zero

For j in the old P1 coefficient row J1, the actual old kernel contains
the free left-T orbit

    theta_j(t)=((t-epsilon(t)) tensor a j,epsilon(t)j) in K.

Choose one of these free orbits, and let theta in M=Hom_T(X,A) be
supported on either vertex-1 or vertex-2 free T summand of X, with its
value at 1 equal to theta_j(1). This entire family of theta acts as zero
on W. The first-channel output is in the killed K. The second-channel
output modulo IA is in the killed J1 summand of A/IA.

In each reduced balanced module F_i these same operators detect every
coefficient of the corresponding vertex-1 or vertex-2 part of X_i.
Indeed their images are old free coefficient orbits, disjoint from the
directed leaf spaces removed in forming U_i. Base change leaves exactly
T/I, T/I^2, T, T, T on these orbits. Thus evaluation on this family is
injective on each of those two spaces of X_i.

A B-map W->F_i induces an R-map

    d:R0/J0=W/ann_M W -> X_i=F_i/ann_M F_i.

Compatibility with every theta just displayed forces d to vanish at
vertices 1 and 2. The source has zero vertex-0 space, so d=0. Hence
its image lies in ann_M F_i. Since that annihilator is killed by M,
the map also kills WM=N. Conversely every R-map R0->ann_M F_i defines
a B-map W->F_i. Therefore there is an actual natural identification

    Hom_B(W,F_i)=Hom_R(R0,ann_M F_i).              (1)

For every inflated target D the corresponding identity is immediate:

    Hom_B(W,D)=Hom_R(R0,D).                       (2)

This proves the whole outgoing comparison. It does not assume that an
endomorphism of a quotient coefficient module commutes with all of S.

## 2. The explicit outgoing row

In the G16 order

    P0,P1,P2,F1,F2,F3,F4,F5,Z,Y,Axy,Z0,S2,S0,J,X

the outgoing row is

    v_W=(6,5,5,23,51,58,58,58,2,2,12,6,0,0,5,5).              (3)

Here is a direct way to recover all entries. Maps R0->D are determined
by p=f(a),q=f(b) satisfying

    q j=p(xj),   q c=p z_12(1),   q d=p z_12(y).

For P0 they have p=lambda a+t, q=lambda b+zeta z, giving dimension six.
For P1,P2,X, the parameters are p=t and q=zeta z, giving five.
For J they are p in T/I^2 and q in its two-dimensional socle, again five.
Y and Z allow two independent top images; S0 and S2 allow none.
The terminal relations defining Axy and Z0 leave the same P0-type
coefficient equations, giving dimensions twelve and six.

For the five balanced targets write ann_M F_i=U_i plus K_i^o,
U_i=O_i plus P2^(b_i), and K_i^o=ker(rho_i:O_i->X_i), with
b=(1,3,3,3,3). The actual constituent lists give

    h(R0,O_i)=(9,19,23,23,23),
    rank[rho_i Hom(R0,O_i)]=(0,2,3,3,3).

The rank statement follows from the same displayed generator maps:
coefficient-valued maps and Y maps are killed; the remaining directed
P0-type maps have x,y images for i=2 and x,y,z images for i=3,4,5.
Consequently

    h(R0,ann_M F_i)=2h(R0,O_i)+5b_i-rank[rho_i Hom(R0,O_i)],

which gives the five entries in (3).

## 3. All endomorphisms of the radical lift

The natural quotient W->R0 gives

    0 -> Hom_R(R0,N) -> End_B(W) -> End_R(R0) -> 0             (4)

as a split exact sequence of vector spaces. The kernel assertion follows
because a B-map with image in N kills WM and therefore factors R0.
Surjectivity is an actual lifting statement. Every radical endomorphism
of R0 has coefficient-valued images p=t,q=zeta z. It therefore lifts to
W by using this map on R0 and the zero map on N. This is B-linear because
J0 M=0. The identity endomorphism lifts by the identity on both summands;
these lifts span End_R(R0).

Since h(R0,X)=5, h(R0,Z)=2 and h(R0,S2)=0,

    dim Hom_R(R0,N)=4*5+2*2=24,
    dim End_B(W)=6+24=30.                         (5)

The lift of the radical is not being asserted to preserve an arbitrary
splitting of another induced module; it is the explicit coefficient-valued
map for this W.

## 4. The complete incoming column and cross terms

The previously proved incoming functor identity gives

    u_W=u_(J1)+4u_X+2u_Z+2u_(S2).                 (6)

The new coefficient-row column, in the same order, is

    u_(J1)=(4,4,4,9,22,29,32,24,1,0,3,1,4,0,3,4).             (7)

For (7), h(O_i,J1)=(4,7,13,16,8), h(X_i,J1)=(1,3,4,4,4),
and h(S2,J1)=4. The remaining entries follow from a,a' being identities
on the coefficient row, the one-dimensional right socle of T, and the
three-dimensional kernel in the Axy presentation. Thus (6), together
with the old H16 columns, specifies the actual incoming column without
any virtual-module replacement.

For the distinct inflated extension E, the exact identities are

    Hom_B(E,W)=Hom_R(E,J1 plus N),
    Hom_B(W,E)=Hom_R(R0,E).

The constructing proof of `/root/field_reductions`, Section 7 of the
cited frozen E note, supplies

    h(E,J1)=6, h(E,X)=6, h(E,Z)=2, h(E,S2)=0,
    h(R0,E)=9.

It proves these by the explicit extension boundary and lifts of the five
radical endomorphisms of R0; no independent audit is made here. Therefore

    h(E,W)=6+4*6+2*2=34,
    h(W,E)=9.                                     (8)

The full combined source is an actual basic eighteen-object category:
E is inflated of dimension 24, while W has nonzero M action and dimension
68; both are split indecomposable and distinct from all G16 summands.
The source-row Hom matrix is exactly

    [ H16   u_E   u_W ]
    [ v_E    11    34 ]
    [ v_W     9    30 ].                           (9)

Here the complete u_E,v_E are in the cited E note, u_W is (6), and v_W
is (3). Formula (9) is the requested ordinary endomorphism construction.
Its determinant is left to the parent's exact scalar calculation. Neither
the individual singularity proofs nor the two separate negative-unit
pairings determine the global dimension of this combined source.

## Exact scalar verdict

The parent’s [integer matrix certificate](../../../results/cartan-determinant-counterexample/2026-10-24-balanced-negative-adjunction-arithmetic.md) gives dimensions and determinants
9733, -1 for E; 10207, -1 for W; and 10886, -2 for the combined
eighteen-object algebra (9). The combined algebra therefore has infinite
global dimension by nonunimodularity. Its verdict follows from its actual
combined Hom matrix, not from either individual recurrence.
