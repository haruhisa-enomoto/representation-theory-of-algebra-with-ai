# Injective factorization and the coordinate terminal-Tor variant

Date: 2026-09-09T00:58:44+09:00
Agent: /root/boundedness_construction; independently audited and extended with /root
Status: proved/agent; independently audited by /root. No classical resolution.

## 1. Conventions and the actual second syzygy

Let H be the three-vertex NRS algebra over a field k, with arrows

    a_j:1->2, b_j:2->3 (1<=j<=m),   a_j b_k=0 for j!=k.

All modules are right modules and paths multiply in traversal order. Put
r=m-1. The thin colour module V_i has its a_i and b_i equal to 1 and
all other arrow maps zero. Its minimal resolution is

    0 -> P_3^(r^2) -> P_2^r -> P_1 -> V_i -> 0.         (1)

The P_2 blocks are indexed by j!=i; the P_3 blocks by (j,k), j!=i,
k!=j. The first map is b_k into the j-th block and the second is the
row of a_j. In particular

    dim Ext_H^2(V_i,V_l)=r(r-1)+1-[i=l].                (2)

Let A be any finite-dimensional k-algebra and L an H--A-bimodule. Write
L_v=e_v L, and let the left arrow actions be right A-linear maps

    A_j:L_2 -> L_1,       B_k:L_3 -> L_2,
    A_j B_k=0 for j!=k.

Set Gamma=[[H,L],[0,A]], Q_v=e_v Gamma, and

    X_i=V_i tensor_H eGamma = coker(Q_2^r -> Q_1).

Its old part is N_i=coker D_i, where

    D_i:L_2^r -> L_1,    (w_j) -> sum_(j!=i) A_j(w_j).

Write q_i:L_1 -> N_i for the quotient. The map from its head vertex 3
to its old part is

    f_i:L_3 -> N_i,       f_i=q_i A_i B_i.              (3)

The second syzygy K_i=ker(Q_2^r -> Q_1) has head P_3^(r^2) and old
part R_i=ker D_i. Its structure map is

    F_i:L_3^(r^2) -> R_i,
    F_i sends the (j,k)-th copy by B_k into block j.     (4)

Its kernel is Tor_2^H(V_i,L). These assertions follow directly from
(1); in particular K_i means the actual kernel, not the homology
Tor_1 of the induced complex.

## 2. A stronger replacement for terminal injectivity

Assume Tor_2^H(V_i,L)=0. If f_l factors through an injective right
A-module, then restriction gives a surjection

    Ext_Gamma^2(X_i,X_l) ->> Ext_H^2(V_i,V_l).           (5)

Proof. Factor f_l as L_3 --u--> J --v--> N_l with J injective. A map
P_3^(r^2) -> V_l is a row of scalars t_(j,k). Since F_i is injective,
the formula

    F_i((n_(j,k))) -> sum t_(j,k) u(n_(j,k))

defines a right A-linear map im F_i -> J. Extend it to h_0:R_i -> J
using injectivity and put h=v h_0. Then

    h F_i((n_(j,k))) = sum t_(j,k) f_l(n_(j,k)).

Thus the chosen head map and h form a Gamma-map K_i -> X_l. Hence

    Hom_Gamma(K_i,X_l) -> Hom_H(P_3^(r^2),V_l)

is onto. The projective identifications
Hom_Gamma(Q_2^r,X_l)=Hom_H(P_2^r,V_l) commute with restriction to
K_i and P_3^(r^2), respectively. Quotienting by these restriction
images gives (5). This is the map on second Ext induced by the exact
head restriction functor. No splitting of K_i is assumed.

Two sufficient cases are immediate:

* L_3 is injective, using f_l=f_l id_(L_3), recovering claim 84.
* L_2 is injective, using f_l=(q_l A_l) B_l.

The latter holds for every projective/free middle module over a
self-injective A. Thus replacing the terminal module by a
noninjective regular quantum-exterior module, while retaining a free
middle module and zero terminal Tor, cannot remove the head Ext^2.
This includes arbitrary, unequal embeddings B_k; it is not limited
to a common injective-envelope embedding.

## 3. Nonzero terminal Tor in the free coordinate construction

Here is a different obstruction, suggested independently by /root.
It does not assume Tor_2 vanishes. Keep an arbitrary finite-dimensional
A and choose arbitrary r_1,...,r_m in A and

    s_1,...,s_m in rad A.

Take

    L_3=A,       L_2=A^m,       L_1=A^m,
    B_k(t)=(0,...,s_k t,...,0),
    A_j(t_1,...,t_m)=(0,...,r_j t_j,...,0).

The nonzero coordinates in these two formulas are k and j. All
mixed relations A_j B_k=0 hold. The old part of X_l is

    N_l=A_l direct-sum direct-sum_(j!=l) (A/r_j A)_j,   (6)

and f_l(1)=r_l s_l in its distinguished free A_l component.

For each k define Y_k to have head S_3, old part A, and structure
map A -> A given by left multiplication by s_k. Formula (4) gives
an actual direct-sum decomposition

    Omega_Gamma^2 X_i
      = direct-sum_(j!=i,k!=j) Y_k
        direct-sum direct-sum_(j!=i) old ann_r(r_j).    (7)

Indeed the old kernel in the j-th L_2 block consists of a free A
in each coordinate k!=j and ann_r(r_j) in coordinate j. The head
copy indexed by (j,k) maps only to that free coordinate, by s_k.
This proves (7) even if some r_j or s_k is zero or a unit (although
the conclusion below uses s_k in rad A).

Let Q_o=(0,A) be the old regular projective (a finite sum if A is
not basic local). There is an exact projective presentation

    0 -> Q_o --(1,-s_k)--> Q_3 direct-sum Q_o
      --(head id; old (s_k,1))--> Y_k -> 0.            (8)

The old coordinate of Q_3 is A. The two displayed maps compose
to zero because s_k t-s_k t=0, and the kernel is precisely the
set of pairs (t,-s_k t). Thus (8) fixes both the handedness and
which ordered pair is the kernel map.

Applying Hom(-,X_l), a map Q_3 -> X_l is specified by a scalar
c in its one-dimensional head vertex 3 and acts on the old part
by c f_l. A map Q_o -> X_l is specified by n in N_l. Restricting
these maps along the kernel in (8) gives

    c r_l s_l - n s_k.

Consequently there is an exact vector-space formula

    Ext_Gamma^1(Y_k,X_l)
       = N_l / (N_l s_k + k(r_l s_l)).                (9)

Since every s_k and s_l belongs to rad A, the denominator in (9)
is contained in N_l rad A. The quotient therefore surjects onto
top N_l, which has the nonzero top of its free A_l summand.
Combining (7), (9), and dimension shifting proves for every i,l
and m>=2 that

    dim_k Ext_Gamma^3(X_i,X_l)
       >= (m-1)^2 dim_k top N_l
       >= (m-1)^2 dim_k(A/rad A) > 0.                (10)

No injectivity of A is needed, and the r_j are completely arbitrary.
In particular (10) covers every mixture of invertible, radical,
and zero r_j in the quantum-exterior pilot. It proves a positive
third Ext obstruction even when the terminal second Tor alters
or removes some head second-Ext classes.

## 4. An unequal noninjective middle module

Use the quantum exterior A from claim 83 and its two-dimensional modules
N_mu with basis u,v and ux=-mu v, uy=v. Take pairwise distinct mu_k,
let S be the old simple, and choose

    L_3=S,       L_2=L_1=direct-sum_k N_(mu_k).

Let B_k be the socle inclusion S -> N_(mu_k) into coordinate k, and
let A_j be projection to coordinate j followed by its inclusion into
the j-th output coordinate. Then the mixed relations hold and F_i is
injective. Here N_l=(X_l)_old=N_(mu_l), with terminal frame its socle
inclusion. That nonzero map does not factor through an injective:
every S -> A has image in soc A, and soc A annihilates N_(mu_l).
Since A is local self-injective, the same holds for every injective
factorization through a finite sum of copies of A.

Define Y_k=(head S_3, old N_(mu_k), socle frame). Exactly as in (7),
but with no diagonal annihilators, one obtains

    Omega_Gamma^2 X_i=direct-sum_(j!=i,k!=j) Y_k.       (11)

For k!=l every map N_(mu_k) -> N_(mu_l) is a scalar top-to-socle map,
so it kills the source socle. Therefore a map Y_k -> X_l must have
zero head component and has dimension one. For k=l, the old map is
a scalar identity plus a top-to-socle map, and its identity coefficient
is forced to equal its head scalar. Hence

    dim Hom_Gamma(Y_k,X_l)=1+[k=l].                   (12)

In the map Hom(Q_2^r,X_l) -> Hom(Omega^2 X_i,X_l), the parameter in
block j has a nonzero restriction precisely when j!=l. It then acts
by the identity/head map on the unique Y_l indexed by (j,l), and
vanishes on the other Y_k in that block. These nonzero restrictions
are independent. Consequently their rank is r-1+[i=l], whereas
the target dimension in (12) summed over the relation indices is
r^2+r-1+[i=l]. Thus

    dim Ext_Gamma^2(X_i,X_l)=r^2 for every i,l.        (13)

The same projective presentation gives Ext_Gamma^1(X_i,X_l)=0: the
kernel in Hom(Q_2^r,X_l) has dimension 1-[i=l], exactly the rank of
the preceding Hom(Q_1,X_l) differential. Thus this is a genuine
rigid-head construction beyond Section 2's criterion, but every
pair still has positive second Ext. The lost head-map lifts are
replaced by the old top-to-socle maps in (12).

## Scope

The first result removes the requirement that the terminal module
itself be injective: factorization of the actual target terminal
map through an injective module suffices when terminal Tor is zero.
The second result closes the natural free coordinate variant with
radical B_k, irrespective of which r_j are invertible. Neither
asserts an obstruction for arbitrary L with nonzero Tor_2, or for
zero Tor_2 when the terminal maps do not factor through injectives.
No computation or new literature assertion is used.

## Canonical implications

Claim 84 now uses the stronger injective-factorization criterion for
all ordered pairs. Claim 86 closes the radical coordinate construction
with nonzero terminal Tor. The unequal noninjective-middle example
shows that failure of the factorization hypothesis need not remove
second extensions. The general construction remains unresolved.
