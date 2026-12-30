# An indecomposable cut tower and its second-source return

Date: 2026-10-25T03:23:59+09:00
Agent: /root/field_reductions
Recorded by: /root
The parent requested a coupled replacement for the first cut target,
with row defect one and without a direct T_w summand. The old source,
tower W_m and relative R1 cover are constructing inputs cited below.
Status: `proved/agent` over Q, not independently audited or owner-checked.
No computation or family census is used.

## 1. A specified coupled tower

Retain the encoded coefficient algebra and opposite corner from
`2026-10-25-020607-two-distinct-cut-targets-have-the-required-path-map-and-projective-factorizations.md`.
Thus f is the augmentation idempotent, z=fy, and

    r in e_iTf, i!=f,g,    rf=r, rx=0, ry=w,
    fr=hr=0,              fw=hw=0, wf=0.

The two elements r,w are independent. Write x0inv for the inverse
of x on 1-f, extended by zero on f. The actual reserved-column
construction proves that w x0inv y has a nonzero fourth-column
entry outside the column support of (Tf)y and of kr. The only
vectors annihilated by both right x and right y are k zeta.

For each integer ell>=1, form the actual right R-module

    N_ell=P2^ell / C_ell,
    C_ell=span{w_1, w_j-r_(j-1):2<=j<=ell}.               (1)

All relations are coefficient vectors at vertex two, so C_ell is
the semisimple submodule S2^ell. Its displayed vectors are independent
by their w coordinates. The dimension vector and total dimension are

    dimvec N_ell=(ell(d-1),ell*d,ell*d),
    dim N_ell=ell(3d-1).                                 (2)

In particular N_1=T_w. For larger ell this construction couples the
successive cut relations, rather than taking copies of T_w.

## 2. Actual localness and the Z-map defect

Every endomorphism of N_ell has an ordinary-head matrix A in
Mat_ell(k). Let J_ell be the shift e_j->e_(j-1), with e_1->0.
The relation matrix in (1) is w*Id-r*J_ell. Since r,w are independent,
preservation of its span is equivalent to

    A J_ell=J_ell A.

Conversely every such A acts by its scalar block matrix on P2^ell
and descends. The image of the head map on End(N_ell) is therefore
k[J_ell]. Its kernel has square zero: a head-zero endomorphism sends
every head into the coefficient-terminal socle and kills rad N_ell.
Thus End(N_ell) is split local. In particular N_ell is indecomposable,
and for ell>1 it has no direct T_w summand.

A map Z->N_ell is specified by a vector t=(t_1,...,t_ell) in T^ell
at vertex one, subject to

    tx in C_ell,       ty in C_ell.                       (3)

Multiplying the first relation by f on the right kills tx and w,
but sends r to r. Hence every coefficient of w_j-r_(j-1), j>=2,
in tx is zero. Therefore

    t_1=tau_1+a*w*x0inv,   t_j=tau_j (j>=2),
    tau_j in Tf.

The second equation in (3), at its first coordinate, would place
a*w*x0inv*y inside (Tf)y+kr. The reserved fourth-column entry
forces a=0. Now every t_j lies in Tf, so tyf=0. Applying right f
again shows that ty is a multiple of w_1 only. Generation by x,y
and the unique augmentation socle then give exactly

    Hom_R(Z,N_ell)
      =k j_r^(1) + sum_(j=1)^ell k j_zeta^(j).             (4)

Here j_r^(1) is the r chain in the first block; its d product w_1
vanishes in (1). The zeta maps are the usual coefficient-socle
chains in the separate blocks. Thus h(Z,N_ell)=ell+1 and

    delta(N_ell)=h(Z,N_ell)-dim(N_ell)_1+dim(N_ell)_0=1.   (5)

This proves the desired defect for an actual indecomposable target.

## 3. Maps from the old evaluator quotient have no ordinary head

Keep W_m and V=P0+T_z+P2 from the full-cut construction. Every
T_z->N_ell map has head zero. Indeed a nonzero head vector would
send its defining z line to a vector with left f support, whereas
the relations (1) have left e_i support. Such maps consequently
have coefficient-terminal image and lift through P2^ell.

The same is true of Y_m->N_ell, where

    Y_m=P2^m/<z_1,z_j-f_(j-1)>.

The first source relation forces the first head vector to vanish by
the same left-support argument; induction through its remaining
relations forces all head vectors to vanish. Coefficient-output
maps kill the f-row attachment used in W_m and extend by zero on
Q_A.

Finally an A->N_ell map also has head zero. If the c head has scalar
head vector lambda, the coefficient-product equation at vertex one
reads phi(ft)=lambda*t for every t. Comparing t=1 and t=f gives
lambda*(1-f)=0, so lambda=0. Thus the row map is zero, and the d
coefficient-product equation forces its head vector to vanish too.
The remaining coefficient-head outputs lift to P2^ell.

Applying these observations to the tower pushout shows

    every W_m->N_ell and T_z->N_ell map
    has head zero and factors through old R-projectives. (6)

The factorizations are literal coefficient lifts. They do not follow
from dimensions or from a stable equivalence of cut modules.

## 4. The changed full evaluator and arbitrary activation

For any actual R-map j:N_ell->W_m, define

    U_j=P_W+N_ell,       q_j=(p,j):U_j -> W_m,
    K_j=ker q_j,
    M_j=Hom_k(A_C,K_j),  B_j=R semidirect M_j,
    E_j=U_j(first)+V(second),
    (u,v)theta=(theta pi(v),0),
    G_j=R+Z+E_j+S2,      H_j=Hom_(B_j)(G_j,-).             (7)

Here p is the supplied ordinary cover P_W->W_m. Thus q_j is onto
without any condition on j. The choice j=0 is the canonical initial
replacement; allowing all j states exactly how much activation the
return below tolerates. The image, annihilator and quotient are

    E_j M_j=K_j(first),
    ann E_j=U_j(first)+L(second),
    E_j/E_jM_j=W_m(first)+V(second).                       (8)

The full universal evaluation gives one scalar operator and the
four correction blocks

    alpha:W_m->U_j,  beta:V->U_j,
    gamma:W_m->L,    delta:V->L.

Maps W_m->P_W have radical image by the supplied tower proof, and
(6) gives the same conclusion for W_m->N_ell. Also L lies in rad V.
Therefore only the upper-right beta block can be nonzero on ordinary
tops. The zero-scalar ideal has square with radical image; iterating
raises the finite ordinary radical filtration, so this ideal is
nilpotent. End(E_j) is split local for every j. In particular G_j
is basic: E_j has nonzero evaluation action and is distinct from
the retained inflated objects. This verifies the changed-source
localness rather than importing it from E with first target T_w.

## 5. The full cut-tower prefix returns the old carrier

Let bar:P2^ell->N_ell be the quotient and define

    q_ell:P2^ell+Z -> N_ell,
    q_ell(p,z)=bar(p)+j_r^(1)(z).                         (9)

This is full for G_j. Old projective sources lift through bar.
The only additional Z map in (4) is j_r^(1). Every E_j->N_ell
map factors through W_m+V by (8), and all such maps factor old
projectives by (6) and the two projective summands of V. Every
S2->N_ell map has coefficient-terminal image and lifts to P2^ell.

The literal kernel of (9) has the two chain vectors

    u=(r_1,-z_1),       v=(r_1,-z_2),

and the ell independent terminal relation vectors t_j from (1).
Its products are exactly u a'=v, u d=t_1 and u c=0; its coefficient
ideal action is zero. Hence

    ker q_ell = Z_d + S2^(ell-1),
    Z_d=(0,k,k^2; a'u=v, du=t_1, cu=0).                  (10)

The full cover P1+S2^2->Z_d and its graph kernel R1=rad P1 are
the maps constructed in
`2026-10-25-023143-the-distinct-cut-target-has-a-full-two-step-radical-prefix.md`.
Their fullness remains literal here: the inflated quotient W_m+V
in (8) is unchanged, and every map from it to Z_d has terminal
image and factors S2. Adding identities on the retained extra
S2 summands in (10) gives the actual projective prefix

    0 -> H_j(R1) -> H_j(P1)+H_j(S2)^(ell+1)
      -> H_j(P2)^ell+H_j(Z) -> H_j(N_ell) -> 0.            (11)

Thus the longer coupled target returns the same Z_d carrier, with
additional retained simple summands. No T_w direct summand of N_ell
has been used.

## 6. Two second-source defects force the return for every activation

Use the 2m+3 maps into R1 constructed in
`2026-10-25-023143-the-loopless-negative-unit-tower-retains-an-actual-cut-target-return.md`:
two maps per first tower head, with images a'-c and d; the first
W_m->A->R1 map; and the two second-T_z maps with images a'-c,d.
For (7), compose the first maps with q_j and keep the two second
maps unchanged. This gives

    Theta_j:E_j^(2m+3) -> R1.                             (12)

All changed-source fullness and minimality conditions hold. The
ordinary cover of R1 still factors using only P_W in first U_j,
where q_j=p. The Hom space from the evaluator still factors through
the same W_m+V quotient. For minimality, every W_m->U_j map has
radical image by (6), as does every T_z->U_j map. Therefore radical
precomposition kills the same 2m+3 independent directed-head
coordinates as in the cited construction. Thus (12) is again a full
right minimal approximation.

Let C_j=ker Theta_j. The scalar-operator argument then gives the
natural equality

    H_j(C_j)=H_j(C_j intersect (ann E_j)^(2m+3)).          (13)

Crucially, each of the TWO second-T_z maps in (12) vanishes on
the entire first U_j. In their two separate source copies, the
first N_ell is an actual direct summand of ann E_j and is killed
by Theta_j, even when j is nonzero. Consequently (13) gives

    H_j(N_ell)^2 | Omega H_j(R1).                         (14)

For j=0 all 2m+3 first N_ell copies split, but the two copies in
(14) suffice for every activation. This is the restriction-rank
mechanism of
`2026-10-25-023544-annihilator-valued-operators-force-a-relative-kernel-summand.md`,
with two specified zero restrictions; no Hom-dimension bound is
needed.

The minimal cover (12) has nonzero kernel by (14), so H_j(R1) is
not projective. Combining (11) and (14) gives the same finite-pd
contradiction: if pd H_j(N_ell)=t were finite, then (11) gives
pd H_j(R1)=t-2, while (14) gives t<=t-3. Thus all algebras
End_(B_j)(G_j) in (7) have infinite global dimension.

This is a structural obstruction for the specified coupled tower,
every ell,m>=1 and every j:N_ell->W_m. It does not decide other
target extensions. Its useful boundary is sharper than the absence
of a direct T_w summand: the two retained second-source defects
kill the first target and return its path carrier unchanged.

Source provenance: frozen scratch SHA256 `f1d722a47fa9e30b73c304fbf74a9b4040a031fc404d18296214e3b9ca27834c` before date, link, and current-status normalization.
