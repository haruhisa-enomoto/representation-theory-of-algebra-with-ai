# The triple source: the S0 prefix and the f0 vertex simple

Date: 2026-10-25T03:55:42+09:00
Agent: `/root/field_reductions`.
Coauthor construction: `/root` selected the retuned triple;
`/root/graded_realization` supplied the active comparison module T_R,
its annihilator detection, and the proposed two-map S0 cover. The
source and mutual Hom constraints are supplied by
`/root/geometric_orientation`. Status: `proved/agent` over Q, not
independently audited or owner-checked. No computation is used.
This note leaves the global dimension of the triple open.

## 1. Modules and actual maps

Use the identity-domain source

    D=A_C,       K=B_b,       B=R semidirect Hom_k(D,K),
    E=U(first)+D(second),       (u,d)theta=(theta(d),0),
    G3=R+Z+S2+E+N0+Nc+Nd,
    N0=N(f0),       Nc=N(c),       Nd=N(d),
    H=Hom_B(G3,-).

Here f0 is the coefficient vector f at vertex zero of D. The
negative-unit triple uses m=d-3=318348. All maps below hold for
every positive m. The cyclic sources have the actual formulas

    N(v)=P_i+K,       (p,k)theta=(0,theta(vp)),
    Hom_B(N(v),E)=U_i+kv,
    j_v(p,k)=(k,vp).                                    (1)

Their source and basicness are constructed in
[CYCLIC-DOMAIN-CUTS-AND-EXACT-MULTI-BORDER.md](2026-10-25-034759-cyclic-domain-cuts-have-an-exact-incidence-corrected-cartan-factor.md).
The triple comparison is in Section 5 of
[CYCLIC-DOMAIN-COMPARISON-AND-C-RETURN.md](2026-10-25-034759-cyclic-domain-cuts-have-full-comparisons-with-explicit-action-kernels.md).

Let Qa be the three-vertex identity chain: a and a' act as the
identity, while b,c,d and the coefficient ideal act by zero.
Let q_a:P0->Qa be its ordinary cover, and put

    B_a=ker q_a.

The map P0->D with head f0 has image the actual Qa chain: right
x kills f, and right y sends f to the cut vector z, now zero.
Its kernel is therefore B_a as well. Write chi_D:D->S0 for the
coefficient augmentation at vertex zero, zero elsewhere. Define

    chi_U:U->W_m->A->S0

by the corresponding first-quotient augmentation. It is nonzero
on the P0 head of U and kills K. These maps determine

    alpha:E->S0,       alpha(u,d)=chi_U(u),
    beta:E->S0,        beta(u,d)=chi_D(d).                (2)

Both are B-linear because K is killed by chi_U and S0 is inflated.

## 2. Full minimal cover of H(S0)

The map

    (alpha,beta):E+E->S0                                (3)

is a full right add(G3) approximation. Here are all source lifts.

* The old P0 top map lifts through the first component: use the
  actual P0->U map supplied by the ordinary presentation of U,
  followed by U->E. The other old projectives have no S0 maps.
* Z and S2 have no maps to S0.
* Every E->S0 factors through W_m+D. Each of these two modules has
  exactly one S0 top, giving precisely the two maps in (2).
* Every N0->S0 map factors through its P0 quotient. Its top map
  lifts through beta by the actual j_(f0):N0->E in (1).
* Nc and Nd have ordinary quotient P2 and hence no S0 maps.

The supplied identity-domain factorization theorem says that
every radical endomorphism of E has zero evaluation operator
and ordinary-radical image in U. Therefore alpha and beta kill
precomposition by rad End_B(E). Their two independent classes
in Hom(E,S0) cannot generate one another by radical maps. Since
End_B(E) has scalar residue, this proves right minimality of (3).
Thus applying H gives an actual projective cover.

Its literal B-kernel is

    C_0={ (u1,d1,u2,d2) in U+D+U+D :
                     chi_U(u1)+chi_D(d2)=0 },           (4)

with action

    (u1,d1,u2,d2)theta=(theta(d1),0,theta(d2),0).         (5)

Consequently the precise first prefix is

    0 -> H(C_0) -> H(E)^2 -> H(S0) -> 0.                (6)

Formula (4) retains the coupling between the first U coordinate
and the second D coordinate. No sourcewise replacement of C_0
by its annihilator is asserted for G3. In particular the new
cyclic sources can see its second coordinates.

## 3. T_R and the new N0 vertex simple

The ordinary top map N0->S0 has literal kernel

    T_R^+=R0+K,       (r,k)theta=(0,theta(f nu(r))),      (7)

where nu is the restriction to R0 of the row map P0->J1 with
head sent to 1. Changing the sign on its K coordinate identifies
(7) with the T_R convention in the triple-comparison note.
The image of f nu in D is the path submodule Z_f, with vectors
f at vertices one and two. Hence

    ann_M T_R=B_a+K.                                    (8)

Every G3 map into T_R is annihilator-valued. Inflated sources
already have this property. For an E source a nonzero evaluation
operator would require the image of its entire D quotient to
be seen in the action-source image Z_f; the full rank-one
evaluation equations exclude this, since Z_f is a proper
subspace of D. Equivalently the putative scalar operator would
give a map D->R0 whose composite f nu is a nonzero scalar
identity on D, which is impossible.

For the three cyclic sources, (1) says that their possible
second action-source directions are respectively kf0,kc,kd.
None meets the corresponding component of Z_f: its vertex-zero
component is zero and its vertex-two line is kf. Thus these
operators also vanish. This is the actual detection argument
supplied by the graded agent, and gives the natural identification

    H(T_R)=H(B_a)+H(K).                                 (9)

The map H(N0)->H(S0) has image exactly the simple at the N0
vertex, denoted s_(N0). Indeed maps from every old source into
N0 are annihilator-valued and have zero P0-head component;
their composites to S0 vanish. Nc and Nd have simple ordinary
top S2, and any map from them to N0 also has zero P0 top.
At N0 itself the endomorphism residue acts by scalars on that
simple top. Therefore

    0 -> H(T_R) -> H(N0) -> s_(N0) -> 0                 (10)

is the minimal projective-cover sequence at the new vertex.
In particular

    Omega s_(N0)=H(B_a)+H(K).                            (11)

This does not make N0->S0 a full approximation. Its H-cokernel
is supported at P0 and E, with dimensions one and two respectively:
the old P0 top map and the two maps (2) do not lift to N0. The
actual H(S0) cover remains (3).

## 4. The full Qa cover and the precise remaining obligation

Define

    q=(q_a,j_Z):P0+Z->Qa,                               (12)

where j_Z is the radical-chain inclusion. Its literal kernel
is R0: for r in R0, the embedding is

    r -> (r,-j_Z^(-1)q_a(r)).                           (13)

The image q_a(R0) is exactly the path submodule Z, so (13) is
well-defined, R-linear, and accounts for the entire kernel.

Map (12) is full for G3. Old projectives lift its ordinary
epimorphism, Z lifts by its displayed component, and the S2
socle map lifts through Z. Every E->Qa map has terminal-socle
image and factors through S2: on A or D the coefficient row
is generated by the c coefficient products, so its image in
Qa is zero; the remaining attached heads may only map to
the terminal Qa line. The same applies to the tower heads
in W_m, and their attachments are killed. Finally each new
cyclic source has ordinary projective quotient P0 or P2;
its maps to inflated Qa factor that quotient and lift (12).

The P0 component is minimal because its vertex-zero head
cannot be produced by Z or by the terminal-valued E maps.
Although N0->Qa can have a nonzero head, every P0->N0 map
lands in its annihilator and has zero P0-head component, so
it cannot factor the displayed P0 cover. The Z component
is minimal because every Z->old projective->Qa map is zero,
while E->Qa has zero vertex-one image. A factorization through
any cyclic N(v) would give a factorization through its ordinary
projective quotient, already excluded. Therefore

    0 -> H(R0) -> H(P0)+H(Z) -> H(Qa) -> 0               (14)

is a minimal projective-cover sequence.

Equations (6), (11), and (14) are the completed new prefixes.
They do not yet bound the relative projective dimension of
H(B_a). The ordinary sequence

    0 -> B_a -> P0 -> Qa -> 0

cannot be treated as H-exact at Qa: its retained Z radical
inclusion does not lift through P0. Resolving H(B_a), or the
coupled kernel C_0 in (4), requires a further actual relative
approximation. This is the precise remaining S0-side obligation;
no finite- or infinite-global-dimension conclusion for the
retuned triple is drawn here.

## Provenance

Promoted by /root from the frozen constructing-agent return. Original SHA256: `1355e06a58e59e816976f4c279085ae0440c555973316b5cde60d4c3f81008a9`. No independent mathematical audit was performed.
