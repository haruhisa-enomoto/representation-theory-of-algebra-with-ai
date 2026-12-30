# All vertex-preserving lower endomorphisms of A10

Date: 2026-10-10T05:11:46+09:00
Agent: /root; constructing proof by /root/adjoint_construction
Construction direction: /root.
Constructing agent: /root/adjoint_construction.
Status: proved/agent; not independently audited or owner-checked.
No QPA computation or parameter enumeration. This is a finite
normal-form and actual-bimodule argument.

## 1. The complete family and result

Let A have traversal arrows a1,a2:U→V, b1,b2:V→U and relations
b_j a_i=0. Let rho:A→A preserve the two vertices. Its a- and
b-arrow maps are arbitrary2×2 matrices R_a,R_b. Write

    r=rank R_a,       s=rank R_b.

Use either of the following fixed ideals:

    I0=Ae_UA,                              dim(A/I0)=1,
    I0=ker(A→k(U --a1→V)),                 dim(A/I0)=3.

For N={}_rho A_A and L={}_rho I0, put

    C=[[A,0],[N,A]],
    I=[[I0,0],[L,0]],
    E=C/I,
    R=End_(T(C))(T(C)⊕DE).

The ideal condition holds for every rho: I0 is an ideal of the
external A, so rho(d)i belongs to I0. No separate invariance
condition rho(I0)⊆I0 is needed.

C and E have finite global dimension. The resulting mirrors have
dimension96 and108, respectively. The conclusion over every field is

    r=s=2: both regular injective dimensions are finite;
    otherwise: both regular injective dimensions are infinite. (1)

Thus no member of this complete vertex-preserving family refutes GSC.

All these returns have zero action on K0. The conclusion (1) comes
from actual maps, kernels, and surviving regular seeds.

## 2. What normal-form changes preserve

Every independent invertible linear change of the a-space and of
the b-space extends to an automorphism of A. Precomposition of rho
by such an automorphism is merely a change of the lower diagonal
algebra. Postcomposition, together with the same change of the
external A and its right regular module, changes the pair (A,I0)
accordingly and transports the entire C,I,E mirror diagram. These
isomorphisms preserve the actual tensor pairing, its adjoints, and
the regular seeds.

For I0=Ae_UA, all these postchanges preserve I0, so the rank pair
(r,s) completely controls the required normal form.

For the old quotient ideal, the a-part of I0 is the line k a2.
Postchanges preserving I0 form its stabilizer. Rank1 a-images
therefore have two positions: contained in k a2 or transverse to it.
They normalize respectively to the line k a2 or k a1.
Ranks0 and2 have the usual single normal form. The b-space is
unrestricted in either ideal.

We carry both rank1 positions below. The proof uses only the rank
and the span of the retained a-images, and therefore closes both.
It does not assume that their bimodule kernels are isomorphic.

After these changes the lower domain has r active a-arrows and
s active b-arrows, mapped to independent external arrows; the
remaining lower arrows map to zero. We can arrange that active
b-images are b1,...,b_s. When s=2 their action is the identity.
When r=2 the a-action can be taken to be the identity.

## 3. The exact split portion of the derived evaluation

Write P_i=e_i A for right projectives, I_i=D(P_i) for left
injectives, and S=S_U. Put

    M_U=D(e_U I0),       M_V=D(e_V I0)=S².

The exact return on the top A-block is

    K=cone(DL⊗_A^L N --t--> DI0)⊗_A^L−,
    t(phi⊗n)(i)=phi(ni).                                     (2)

A projective diagonal resolution of A has vertex terms in degree0,
one Ae_source⊗e_target A for each arrow in degree−1, and
Ae_V⊗e_V A for each relation b_j a_i in degree−2. Its differentials
are

    d1(x⊗y)_alpha=x alpha⊗y−x⊗alpha y,
    d2(x⊗y)_(b_j a_i)
       =(x b_j⊗y)_(a_i)+(x⊗a_i y)_(b_j).

Exactness follows by the formal-path cut decomposition; each
forbidden boundary is one b_j a_i and the relations have no overlaps.
Tensoring the ends with DL,N replaces every middle arrow action by
rho of that arrow. The evaluation t is multiplication in degree0.

Let q=2−r and p=2−s. Retain the vertex terms, active arrows, and
relations between active arrows as one subcomplex. Everything else
splits off, because each killed arrow has zero d1 and a relation
with one killed arrow maps only to that arrow's term.

Let

    C_s=cone((M_V)^s --(b1,...,b_s)--> M_U),
    Z_r=P_U/(sum of the r active a-images P_V).

The map P_V^r→P_U is injective, so Z_r is the displayed ordinary
right module, with resolution P_V^r→P_U. The cone (2) has actual
A-bimodule direct summands

    (C_s⊗P_V[2])^q,
    (M_V⊗Z_r[2])^p,
    (M_V⊗P_V[3])^(pq).                                      (3)

The last group comes from relations between two killed arrows.
The remainder is the active-subalgebra evaluation cone; no
vanishing or splitting is assumed for it.

For the nonnilpotent ideal, M_U=I_U. If s≥1, the displayed map
S^(2s)→I_U has rank1 and image the simple socle. Therefore

    C_0=I_U,
    C_s=I_V²⊕S^(2s−1)[1],       s≥1.                         (4)

For the old ideal, M_U=I_V⊕S² and every b-action is zero, so

    C_s=I_V⊕S²⊕S^(2s)[1].                                   (5)

These decompositions retain the actual maps: (4) uses
I_U/S=I_V², and the unused source copies have zero map.
The maps in (5) vanish on the specified basis of the ideal.

## 4. Both ranks deficient: two conservative detectors

Suppose r<2 and s<2, so p,q are positive.
The last two summands of (3) imply that K(X)=0 forces

    P_V⊗_A X=0,       Z_r⊗_A^L X=0.

The triangle P_V^r→P_U→Z_r then forces P_U⊗_A X=0.
Consequently X=0 and K is conservative.

The right adjoints of the same explicit summands, together with
the first group, detect the left output generators. They contain
S and either I_U (the nonnilpotent s=0 case) or I_V. Both pairs
generate Perf(A), using

    0→S→I_U→I_V²→0.

Indeed a summand U⊗V has right adjoint DV⊗RHom_A(U,−);
DV is a nonzero complex in every use above. Thus K^R is
conservative as well. Both conclusions are about actual objects,
despite K_*=0.

## 5. Full b-rank, deficient a-rank

Suppose s=2 and r<2. Formula (3) still gives copies of
I_V⊗P_V[2] and S⊗P_V[3] by (4)–(5). These output generators
make K^R conservative. They also show

    K(X)=0 ⇒ e_V X=0.

The latter kernel is thick(S): all cohomology modules are sums
of S, and bounded truncations put such a complex in thick(S).

In the other direction K(S)=0 follows from the actual evaluation,
not an Euler calculation. The left S-resolution is

    0→(Ae_V)² --(b1,b2)--> Ae_U→S→0.

Since rho fixes the full b-space, the maps x↦rho(x) give a
comparison from this lower projective resolution to N tensored
with the same upper resolution. It commutes with both b maps
and induces the identity on the terminal S. After tensoring DL,
evaluation identifies the resulting map with the identity of
the two complexes

    (M_V)² --(b1,b2)--> M_U.

Thus the evaluation defining K(S) is an isomorphism. Consequently

    ker K=thick(S).                                          (6)

There are no later mortal layers. If K(X) lies in thick(S),
then e_V K(X)=0. But the I_V⊗P_V[2] direct summand in (3)
has nonzero V component in I_V, forcing e_V X=0. By (6),
K(X)=0. Therefore

    ker K^n=ker K for every n≥1,

while K^R is conservative.

## 6. Full a-rank, deficient b-rank

Suppose r=2 and s<2. Let B be the subalgebra on both a-arrows
and the s retained b-arrows. The killed-b ideal J is

    A=B⊕J,
    J=Be_V⊗k^p⊗S,
    J⊗_B^L J=0,       p=2−s>0.

A and J are projective as left B-modules. The exact relative
resolution gives B⊗_A^L B=B⊕J[1]. On the endpoints of (2) this
produces one ordinary relative induction term and

    T[1],       T=S⊗k^(2p)⊗S.

The ordinary evaluation is surjective with kernel T.
Its extra component T[1]→DI0 is zero, since the source and target
are ordinary bimodules with Hom(T[1],DI0)=Ext^(−1)(T,DI0)=0.
Hence the actual bimodule return is

    K=T[1]⊕T[2].                                             (7)

Put V=k^(2p)[1]⊕k^(2p)[2]. Because S⊗_A^L S=k,

    K^n=K⊗_k V^(⊗(n−1)).

The scalar recurrence coefficient V is nonzero. Thus both K and
K^R have kernel filtrations stabilized at1. This includes s=0
and s=1, over every field.

If r=s=2, rho is an automorphism. Its left-regular twist is free,
and the evaluation in (2) is an isomorphism. Thus K=0.

## 7. Whole-mirror adjunctions, not only compressed returns

For both ideals I0 is a right A-generator, using the decompositions

    (Ae_UA)_A=P_U⊕S²,
    (old I0)_A=P_V⊕S⁴,

and the resolution 0→P_V²→P_U→S→0. Therefore DI generates
the top inflated copy J Perf(A). Write Q=JH, H=aQ. Its right
adjoint H^R is conservative. The exact iteration formulas are

    Q^n=J K^(n−1)H,
    (Q^R)^n=H^R (K^R)^(n−1)J^R.                              (8)

Sections4–6 give bounded mortal filtrations for both Q and Q^R:
at1 when both ranks are deficient; by2 on the remaining singular
strata. In the automorphism case Q²=0.

Let Bmirror=[[C,0],[DE,E]]. With top restriction a_C and inflation
J_C, the full ordinary realization has

    F=J_C a_C nu_Bmirror,
    F^h=J_C Q^(h−1)a_C nu_Bmirror,
    (F^R)^h=nu_Bmirror^-1 J_C(Q^R)^(h−1)J_C^R.

Thus both full filtrations stabilize by3 in all singular strata;
when rho is invertible F³=(F^R)³=0.

The actual bounded-mortality lemma converts either eventual
adjunction test into the other. For example, if F^a epsilon is
invertible and ker F^n stabilizes at N, F^R preserves the mortal
subcategory. For mortal X, the identity

    Hom((F^R)^N X,(F^R)^N X)=Hom(F^N(F^R)^N X,X)=0

makes (F^R)^N kill it. Triangle identities put the actual unit
cones there. The reverse argument uses the stabilized filtration
of F^R. Hence these are complete ordinary GSC conclusions.

Both corrected regular seeds are retained:

    W=a_C nu_Bmirror²(Bmirror f_E),
    Zopp=J_C^R nu_Bmirror^-1(Bmirror f_E)
        =nu_C a_C nu_Bmirror^-2(Bmirror f_E).

The right criterion is Q-mortality of W; the left is Q^R-mortality
of Zopp. No replacement of Zopp by an uncorrected bottom object
is used.

## 8. A surviving seed in every singular stratum

The right lower injectives D(Cf_i) are also summands of DE.
Their individual evaluation correction is an isomorphism, so
their complete right seeds are

    W_i=nu_C(Cf_i).

For every vertex-preserving rho, the left-projective Euler matrices
are

    H_A=[[5,2],[2,1]],
    H_C=[[H_A,0],[H_A,H_A]],
    (nu_C)_*=[[I,I],[−I,0]],
    aQ_*=(Q0)_*[I,I].

Consequently

    [aQW_U]=(Q0)_* e_U =
       (1,0) for the nonnilpotent ideal,
       (2,−3) for the old ideal.                              (9)

If r,s<2, these nonzero classes give nonzero seed images and the
conservative K preserves them forever.

If r<2,s=2, the Euler characteristic of e_V(aQW_U) is the
linear functional (2,1) on (9), equal to2 or1. Therefore that
actual complex is nonzero. By (6), aQW_U is not in ker K.
The stabilized kernel filtration keeps every later K-image nonzero.

If r=2,s<2, the Euler characteristic of
S⊗_A^L aQW_U is the first coordinate of (9), equal to1 or2.
Thus this scalar complex is nonzero. Formula (7) and its nonzero
scalar recurrence keep every later image nonzero, even after
their Euler classes vanish.

Therefore W_U survives all Q powers whenever rho is singular.
The complete right regular dimension is infinite, and Section7
forces the left dimension infinite. If rho is invertible,
nilpotence of the full functors makes both sides finite. This
proves (1).

## 9. Numerical invisibility and the new boundary

For every rho the top inflation has K0 matrix [I;−I], because the
N-column dimension matrix equals H_A. Together with aQ_* above,

    K_*=aQ_* J_*=(Q0)_*[I,I][I;−I]=0,
    Q_*²=0,       F_*³=0.

These numerical identities hold on both the finite and infinite
branches. They do not decide regular-seed mortality.

The classification closes precisely the vertex-preserving
endomorphism twists of this fixed A10, with the two specified
ideals. It does not close an arbitrary finite-global-dimension
lower algebra or a lower module whose derived evaluation has
genuinely coupled extra cells. Such a changed lower action is the
remaining inverse-realization target.


## Canonical implications

All vertex-preserving A10 lower endomorphism twists, for the two stated ideals, are closed as GSC targets. Their nonzero Euler-invisible derived returns are explicit reusable ingredients. A different lower algebra or a genuinely coupled derived evaluation remains open.
