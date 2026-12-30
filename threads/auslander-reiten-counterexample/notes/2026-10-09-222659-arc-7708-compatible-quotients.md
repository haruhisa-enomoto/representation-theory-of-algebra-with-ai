# Compatible quotients give an ARC algebra of dimension 7708

Date: 2026-10-09T22:26:59+09:00
Agent: /root
Status: proved/agent, using the exact rational finite certificate below

There is a split basic rational ARC algebra of dimension **7708**, with
eight simple modules and a displayed nonprojective Gorenstein-projective
witness of dimension 110. Its symmetric trivial extension has dimension
**15416** and gives a Tachikawa II counterexample. This improves the
previous ARC dimension 8536 by 828. These are constructing-agent proofs;
independent audits remain deferred.

The construction combines two 1152-dimensional subbimodules with a
324-dimensional intersection. Their lifts are chosen together in the
original 9688-dimensional construction, before taking either quotient.
Their compatibility is essential: two
separately eligible subbimodules need not have an eligible sum. A small
derived comparison certifies the necessary common lift. The
[computation manifest](../../../results/auslander-reiten-counterexample/arc-7708-quotient.md)
states the finite scope, generator, verification command, and data provenance.
All-degree vanishing follows from the complete-resolution argument in
Section 5, not from a finite Ext window. Full connecting action matrices
remain unexpanded.

Mathematical modules are left modules unless a right module is specified.
Paths in the finite presentations multiply in traversal order. The field
is Q throughout; an unsubscripted tensor product is over Q.

## 1. The retained construction

Use the rational construction and notation in the
[dimension-8536 proof](2026-10-09-214034-arc-8536-extendable-row-quotient.md).
Thus C has vertices e,f, arrows x:e→e, u:e→f, t:f→e, and relations

    x²=0,       utu=3xu,       tut=6tx.

Put B=C tensor C, beta(x)=−x, beta(u)=u, beta(t)=−t, and
E=B semidirect (DB)_(beta tensor beta). The relative complex

    L=[Ce tensor_(Q[x]/x²) eC → C]

defines the side-projective kernel for the two normalized branch
extensions. Let A be the five-vertex split basic algebra Morita equivalent
to E skew C_2 under factor interchange. Its dimension is 232, and its
vertices, in the order used below, are

    0=ee+,       1=ee−,       m={ef,fe},       p=ff+,       q=ff−.

Write V and F for the resulting A-bimodules. Both are projective separately
on the two A sides. Let h=e_0+e_1+e_m+e_p and put

    R=hAh,       V'=hVh,       F'=hFh.

The inherited dimensions are dim R=190 and dim F'=9308. Both A and R are
weakly symmetric. The previous triangular algebra before the first row
quotient is [[R,0],[F',R]], of dimension 9688.

The distinguished simple X=S_p has a complete A-projective resolution P
whose terms all belong to add(Ah). Its restriction P'=hP is a complete
R-projective resolution. The old triangular witness has dimension 110,
and its complete self-Ext is supported in degrees −1 and 0. These
all-degree inputs retain the provenance of the linked construction.

Set

    P_l=R e_m,       P_r=e_m R,
    J_l=hA e_q,      J_r=e_q A h.

Here dim P_l=dim P_r=64 and dim J_l=dim J_r=18. Both J modules have
simple top and socle at m. For J_l these assertions also follow from
Frobenius duality and the corresponding right assertions: the Nakayama
automorphism fixes the vertices and h. The recorded right dimension
vector is (2,6,8,2).

In the stored fifteen-arrow presentation of A, the only arrow out of q
is a14:q→m and the only arrow into q is a12:m→q. Define

    zeta_r=a14 a9 a4 a1 a2 a7 in e_q A e_m,
    zeta_l=a9 a4 a1 a2 a7 a12 in e_m A e_q,
    z_m=a12 zeta_r.

The finite calculation checks that zeta_r and zeta_l are corner socle
elements, that z_m is a nonzero primitive A-socle element, and that

    zeta_l a14=−z_m.                                      (1)

Consequently the following maps are injective, since they are nonzero
on their essential simple socles:

    J_l → P_l,       x ↦ x a14,
    J_r → P_r,       b ↦ a12 b.                            (2)

## 2. A finite criterion for compatible lifts

Let S_i^r denote the right A-simple at i. Put

    G=S_m^r tensor_A V.

Let K be the two-dimensional right A-module with top S_q^r, radical
S_m^r, and a14 acting as the identity between those one-dimensional
components. Equivalently K=e_q A/(e_q rad(A)²). There is an exact sequence

    0 → S_m^r --a14→ K → S_q^r → 0.

Left projectivity of V gives another exact sequence

    0 → G --iota→ H → G_q → 0,
    H=K tensor_A V,       G_q=S_q^r tensor_A V.            (3)

Suppose there is u in G e_q such that

    u zeta_r ≠ 0,
    the class of u is in ker((top iota)e_q).               (4)

Then there exist w_r in e_m V e_q and w_l in e_q V e_m with

    [w_r]=u in G,       w_l a12=a14 w_r.                  (5)

Indeed, first lift u to w_r. We have

    H=e_q V/(e_q rad(A)² V).

The second condition in (4) says that a14 w_r belongs to

    e_q rad(A)² V e_q + e_q V rad(A)e_q.

The unique outgoing and incoming arrows at q give, respectively,

    e_q rad(A)² V e_q = a14(e_m rad(A)V e_q),
    e_q V rad(A)e_q = (e_q V e_m)a12.

Subtract the resulting left-radical correction from w_r. This leaves
its class u unchanged and gives (5). Every choice here is a finite
rational linear solve.

Moreover, left projectivity and weak symmetry identify G with z_m V by
[w]↦z_m w. Thus the first condition in (4) gives

    z_m w_r zeta_r ≠ 0.                                  (6)

This argument compares the two lifts in the same bimodule. Independent
right and left row embeddings, without (5), would not suffice.

## 3. The resulting subbimodule has dimension 1980

Using the inclusions (2), form the pushout bimodule

    D=(P_l tensor J_r) amalgamated over (J_l tensor J_r)
      with (J_l tensor P_r).                             (7)

It embeds naturally into P_l tensor P_r as the sum of the two corresponding
external-product submodules. Their intersection is J_l tensor J_r.
Therefore

    dim D=64·18+18·64−18·18=1980.                         (8)

The ambient P_l tensor P_r is an indecomposable injective R-bimodule
with simple essential socle S_m tensor S_m^r. Its nonzero submodule D
has that same essential simple socle.

Define the two maps to V' by

    P_l tensor J_r → V',       a tensor b ↦ a w_r b,
    J_l tensor P_r → V',       x tensor d ↦ x w_l d.

Equation (5) makes them agree on the common submodule: both send
x tensor b to x a14 w_r b=x w_l a12 b. They therefore induce

    Phi:D → V'.

The socle vector z_m tensor zeta_r in the first summand maps to the
nonzero vector (6). Hence Phi is injective. Put N=im Phi⊂V'⊂F'. This
proves both the existence of the combined quotient and the precise
intersection dimension; neither is inferred merely from the sizes of
two row embeddings.

For a finite indexed construction, form the actual G, H, and iota from
the ordered finite construction of V. Compute ker(top iota)e_q with the
ordered rational kernel convention. Take the first basis vector whose
rational preimage u in G has u zeta_r≠0; Section 4 proves that such a
vector exists. Then choose the first rational solution of (5) with free
coordinates zero. This procedure does not require a separately chosen
isomorphism from the computational row model to the actual tensor row.
The bimodule N is generated by

    w_r a14,       a12 w_l,

both in e_m V' e_m. Adjoining the two relations setting these elements
to zero to the earlier indexed presentation defines the new algebra.
The resulting ideal has dimension 1980, not 2304.

## 4. The exact calculation establishing (4)

The certificate computes the inclusion in (3), rather than independently
choosing coordinates for its two tensor rows. This preserves the information
needed to compare its top kernel with multiplication by zeta_r.

Let B_0 be the 116-dimensional basic algebra of (C tensor C) skew C_2,
inside A. Its presentation removes the two dual-ideal loops a1 and a6.
Let P_m^0=e_m B_0 and define

    T=P_m^0 / (a8 B_0+a9 B_0+a10 B_0).

The relative complex L tensor L, transported to B_0, will be denoted by
mathcal L. Directly tensoring its terms gives

    S_m^r tensor_(B_0) mathcal L = N_m[1],
    S_q^r tensor_(B_0) mathcal L = S_q^r,
    K tensor_(B_0) mathcal L = [T --mu→ K].                (9)

Here the last complex is in homological degrees 1 and 0, mu is the top
projection T→S_m^r followed by the radical inclusion into K, and
N_m=ker mu. To see the last description, K has no ee component, so the
degree-two term vanishes. Its degree-one term is the mixed term
(eC/x eC) tensor s_f^r and its interchange partner. Their basic module
is T, with the displayed generators of its annihilator. Multiplication
maps its top onto rad K. The kernel is the mixed module built from
(fC/(tu)fC) tensor s_f^r and its interchange partner. The computed
dimension vectors, in the five-vertex order, are

    T:   (0,0,2,1,1),
    K:   (0,0,1,0,1),
    N_m: (0,0,1,1,1).

Thus (9) sends the original arrow extension to the two-extension

    0 → N_m → T → K → S_q^r → 0.                         (10)

The program resolves S_q^r through degree eight and N_m through degree
six over B_0, lifts (10) to a comparison of those resolutions, and
induces the comparison to A. Write P^q and P^N for these resolutions.
The induced map on the relevant cokernels is

    coker(P^q_8 tensor A → P^q_7 tensor A)
      → coker(P^N_6 tensor A → P^N_5 tensor A).           (11)

Five minimal cosyzygies transport (11) to f:G_q→Y. The inherited
side-perfect construction identifies Y with the projective-free
representative of Omega_A^(−1)G. The calculation obtains

    dimvec G_q=(28,20,32,12,6),
    dimvec Y=(16,16,26,10,10).

Take a minimal projective cover pi:P_Y→Y. Its kernel G_*=ker pi has
dimension vector (16,16,30,14,14) and is isomorphic to G. Pull back pi
along f, obtaining

    0 → G_* --i_*→ H_* → G_q → 0.                        (12)

The two-extension and dimension shifts show that (12) represents (3),
up to the harmless sign of the connecting morphism and compatible
isomorphisms of its end terms. In particular H_* has its full extension
module, including any projective summands; replacing it just by a stable
representative would lose the top information being tested.

QPA gives

    dimvec H_*=(44,36,62,26,20),       dim H_*=188,
    dimvec top G_*=(0,0,1,2,2),
    dimvec top H_*=(1,0,3,2,1),
    dimvec ker(top i_*)=(0,0,0,0,1).

On this one-dimensional q-kernel, a lift to G_* followed by multiplication
by zeta_r has **rank one**. The certificate saves the lift, its nonzero
image, both modules' action matrices, and the inclusion matrices.
It also checks that z_m annihilates G_*. This makes the socle test
independent of the lift through top G_*: since a12 is the only arrow
into q, every vector in (rad G_*)e_q has the form v a12, and

    (v a12)zeta_r=v z_m=0.

Consequently the computed rank establishes (4). The separate row
identifications in the previous certificate alone would not establish it.

## 5. Eligibility, dimension, and all-degree vanishing

All three bimodules

    P_l tensor J_r,       J_l tensor P_r,       J_l tensor J_r

satisfy the complete-resolution conditions in
[the quotient criterion](2026-10-09-184811-corner-projective-freeness-and-perpendicular-module.md),
Section 3. Namely J_r tensor_R P' identifies with e_q P and is exact,
while Hom_R(P',J_l) identifies with Hom_A(P,A e_q) and is exact.
The analogous statements for P_l and P_r follow from their projectivity
and the selfinjectivity of R.

Each external product also has zero tensor with X=S_p: both J_r and
P_r have top at m. The exact sequence

    0 → J_l tensor J_r
      → (P_l tensor J_r) direct-sum (J_l tensor P_r)
      → D → 0

therefore proves that D tensor_R P' and Hom_R(P',D) are exact, and
right exactness gives D tensor_R X=0. Through the embedding Phi,
the same holds for N. Thus all three hypotheses of the quotient
criterion hold for N.

Define

    F_bar=F'/N,       Lambda_bar=[[R,0],[F_bar,R]].

Then

    dim F_bar=9308−1980=7328,
    dim Lambda_bar=190+7328+190=7708.

The quotient is in the off-diagonal radical, so the eight simple modules
remain. Since N tensor_R X=0, the old 110-dimensional cone witness
is annihilated by the quotient ideal and retains the same vector space.
The quotient criterion preserves total acyclicity and every complete
self-Ext group. In particular, for this nonprojective module Z,

    Ext_(Lambda_bar)^n(Z,Z direct-sum Lambda_bar)=0
    for every n>0.

Nonprojectivity follows from its upper component X, since upper components
of projective triangular modules are projective over R. Complete self-Ext
remains supported in degrees −1 and 0, so the inherited symmetric
trivial-extension transfer gives a Tachikawa II algebra of dimension
2·7708=15416. No Iwanaga–Gorenstein assumption on Lambda_bar is needed.

## Canonical implications

The renewed target of a strict improvement over 8536 is achieved at
proved/agent level. The current rational ARC bound is 7708 and the
symmetric Tachikawa II bound is 15416. Both retain eight vertices; the
displayed ARC witness retains dimension 110. The explicit presentation
is indexed by finite rational solves, with two added off-diagonal
relations. New minimal arrow counts and the expanded final action
matrices remain uncomputed. This is not a minimum theorem and does not
resolve the superseded below-5000 target.
