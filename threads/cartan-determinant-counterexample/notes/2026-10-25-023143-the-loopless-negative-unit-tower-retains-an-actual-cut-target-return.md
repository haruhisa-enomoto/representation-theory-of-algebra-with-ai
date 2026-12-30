# The path simple, the radical of P1, and the returned cut target

Date: 2026-10-25T02:31:43+09:00
Agent: /root/field_reductions
Recorded by: /root
Coauthor construction: `/root` proposed the path-simple radical cover,
the reduction to evaluator summands, and the annihilator return.
The cut-target two-step prefix is the constructing input of
`/root/geometric_orientation`. Status: `proved/agent` over Q; not
independently audited or owner-checked. No computation is used.

## 1. The current generator

Use the full-cut asymmetric evaluator with retained terminal simple:

    G=R+Z+E+S2,       H=Hom_B(G,-),       Lambda=End_B(G),
    U=P_W+T_w,       P_W=P0+P2^(m+2),
    q:U -> W_m,      q|T_w=0,
    V=P0+T_z+P2,     pi:V -> A_C=A/kz_2,
    K=ker q,         L=ker pi=R0+X+J_(1-f),
    E=U(first)+V(second),
    (u,v)theta=(theta pi(v),0),  theta in Hom_k(A_C,K).

Here R0=rad P0 and m is positive. The actual source, Hom theorem and
basicness are supplied in
`2026-10-25-020607-the-full-cut-domain-removes-the-extra-socle-and-retains-the-negative-unit.md`.
The chosen negative-unit multiplicity is m=d-4=318347, as constructed
in `2026-10-25-023143-retaining-the-terminal-simple-gives-an-exact-two-defect-determinant-formula.md`.

In particular

    EM=K(first),      ann_M E=U(first)+L(second),
    E/EM=W_m(first)+V(second).                            (1)

Write R1=rad P1. Its coefficient row is J1=(T,T,T), with directed
terminal heads a',c,d. Their left coefficient multipliers are
respectively 1,f,h. The relevant identities are

    f^2=f,   hf=0,   z=fy,   fz=z,   hz=0,
    1,f,h linearly independent.                           (2)

The supplied common-operator calculation says that a radical
endomorphism of E is exactly a zero-scalar-operator matrix

    [ alpha q   beta  ]
    [ gamma q   delta ],                                 (3)

where alpha:W_m->U, beta:V->U, gamma:W_m->L and delta:V->L.
Its image lies in ann_M E. End_B(E) is split local.

## 2. The simple at Z has second kernel H(R1)

Let p:P1->Z send the projective head to the vertex-one generator of
Z, and let j:S2->Z be its terminal-socle inclusion. Then

    (p,j):P1+S2 -> Z                                     (4)

is the full minimal radical right add(G) approximation at Z.

Old projective sources lift through p. Every E->Z map has terminal
image and factors through S2: for W_m this follows from the tower
pushout, and for V only its two terminal-head summands contribute.
End(Z)=k has zero radical, and j accounts for the S2 source. These
are all generator objects, so (4) is full on the radical functor.

The two maps are minimal. The vertex-one value of p cannot factor
through S2, E or another old projective. In particular every E->Z
map factors S2 and Hom(P1,S2)=0. Conversely j cannot factor p:
all S2->P1 maps have coefficient image, which p kills. A factorization
through E also vanishes: S2->E lands in the coefficient-terminal
socles of U+L, whereas all E->Z maps detect terminal heads in W_m+V.
The other old projective paths likewise have zero composite. Thus
both classes remain in the top of the radical representable.

The kernel is the actual inflated graph

    R1 -> P1+S2,    r |-> (r,-lambda_a'(r)),               (5)

where lambda_a' selects the directed a' coefficient. The P1 head
must be zero in a kernel vector, and then its S2 coordinate is
uniquely (5). Therefore, for the Lambda-simple s_Z,

    0 -> H(R1) -> H(P1)+H(S2) -> H(Z) -> s_Z -> 0          (6)

is a minimal projective prefix. In particular Omega^2(s_Z)=H(R1).

## 3. Complete directed-head maps into R1

The tower is

    Y_m=P2^m/<z_1, z_i-f_(i-1), 2<=i<=m>,
    0 -> Y_m -> W_m -> A -> 0,

with pushout class j_f beta_b on R0 and fX in the last tower block.
A map Y_m->R1 sends its i-th head to

    A_i a'+B_i c+C_i d+t_i,    t_i in T at vertex two.

The first relation gives (A_1+B_1)z=0. Each subsequent relation gives

    (A_i+B_i)z-(A_(i-1)+B_(i-1))f=0.

Since f,z are independent, all A_i+B_i vanish. Thus the directed
head choices are independently a'-c and d for each tower head.
Their coefficient multipliers 1-f,h kill f, so every such map kills
both parts of the pushout class. The coefficient-output maps do too.
Every Y_m->R1 map therefore extends across W_m by zero on Q_A.

For A->R1, its coefficient-row map is left multiplication by some
a in Tf. If the directed c-head image is A a'+B c+C d, its
coefficient-product equation is

    A*1+B*f+C*h=a.

Multiplying on the right by 1-f and using (2) forces A=C=0 and
a=Bf. The d-head equation then forces its directed image to be B d.
Thus the only directed A map is the inclusion A->R1, while its two
head coefficient outputs are arbitrary. Combining with the tower,
the directed first-quotient maps W_m->R1 have the basis

    ell_i: tower head i |-> a'-c,       1<=i<=m,
    d_i:   tower head i |-> d,          1<=i<=m,
    j_A: W_m -> A -> R1.                               (7)

Each ell_i,d_i is the zero-Q_A extension just constructed. The
remaining maps W_m->R1 have coefficient-terminal image and factor
through the actual top quotients W_m->S2^(m+2).

The second T_z source is cyclic. Its head may map to
A a'+B c+C d+t precisely when its defining z relation is killed,
namely A+B=0. It therefore supplies two more directed maps

    ell_*:T_z -> R1, head |-> a'-c,
    d_*:T_z -> R1,   head |-> d.                         (8)

Its remaining coefficient-output maps factor S2. The P0 and P2
summands of V are ordinary projective sources.

## 4. A full minimal evaluator cover of R1

Lift (7) to E by its first quotient q and zero second component.
Lift (8) by the second-T_z projection and zero first component.
All these maps are B-linear by (1). Denote them theta_1,...,theta_n,
where n=2m+3, and put

    Theta:E^n -> R1,      Theta=sum theta_i.              (9)

No additional ordinary projective summand is needed in (9). Indeed
the ordinary cover is

    Q1=P0+P2_(a')+P2_c+P2_d -> R1,
    heads |-> coefficient 1, a', c, d.                   (10)

The c,d maps factor j_A through the two first Q_A projective
coordinates of E. The a'-c map factors ell_1 through the first
tower P2 coordinate, so a' factors their sum. At vertex zero,
the P0 coefficient-unit map splits as f+(1-f): the f part factors
the first Q_A P0 through j_A, while the 1-f part factors ell_1
through the map P0->P2 with coefficient value 1-f in I. This proves
a literal factorization of (10) through (9).

Every S2->R1 map has coefficient-terminal image and lifts through
the a'-projective coordinate of (10). Every Z->R1 map is the
coefficient zeta chain and lifts there as well. Old projective
sources lift (10). For source E, (7)--(8) give all directed defects;
the remaining first-W and second-T_z maps factor the retained S2,
and the other second sources are ordinary projectives. Thus (9)
is full on every object of add(G).

To prove minimality, use the 2m+1 directed top coordinates of the
first W_m and the two directed coordinates of the second T_z as
linear functionals on Hom(E,R1). They are independent on (7)--(8).
Each kills theta_j composed with any radical evaluator endomorphism.
For the first coordinates, (3) maps first W_m into rad W_m through
q alpha: maps W_m->P_W have radical image, while q kills T_w.
The gamma part lies in L subset rad V. For the second T_z
coordinates, beta maps T_z into rad P_W, since all maps from this
cut module to old projectives have radical image; its T_w component
is again killed by q. The delta part lies in rad V. All resulting
images in R1 are therefore in rad R1 and have zero directed head.

Consequently the theta_i classes are linearly independent modulo
rad End(E), so the full map (9) is right minimal. Applying H gives
an actual projective cover

    0 -> H(C) -> H(E)^n -> H(R1) -> 0,
    C=ker Theta.                                        (11)

The exact kernel equation, with no chosen ordinary shear, is

    sum_i ell_i(q(u_i)) + sum_i d_i(q(u_i'))
      + j_A(q(u_A)) + ell_*(v_*|T_z)
      + d_*(v_*'|T_z) = 0.                              (12)

Every copy retains its own evaluation action from second V into
first K. Equation (12) alone does not assert an inflated B-kernel.

## 5. Sourcewise annihilator reduction and the literal T_w return

Let C_ann=C intersect (ann_M E)^n. We claim the inclusion induces
an equality of represented functors

    H(C_ann)=H(C).                                      (13)

For every inflated source summand of G, any map to C already lands
in the annihilator. For a map E->C, write its i-th component into
E as lambda_i id_E plus a radical map. Composing with Theta and
using the independent directed coordinates of Section 4 gives
lambda_i=0 for every i. Each component then has image in ann_M E
by (3). This proves (13) on every source summand, hence naturally
as Lambda-modules. It does not assert C=C_ann as B-modules.

Inside ann_M E=U+L, the first T_w_zero is an actual ordinary direct
summand and all action is zero. Every theta_i kills it: the first
maps factor q and the second maps ignore first U. Therefore

    C_ann = T_w^n + C_rest                              (14)

as actual inflated B-modules. Equations (11)--(14) give the natural
direct summand

    H(T_w)^(2m+3) | Omega H(R1).                         (15)

This splitting follows from the sourcewise map calculation; it is
not inferred from an ordinary direct summand of C or from dimensions.

## 6. The actual two-step prefix closes the return

The separate constructing proof
`2026-10-25-023143-the-distinct-cut-target-has-a-full-two-step-radical-prefix.md` supplies the
full exact prefix

    0 -> H(R1) -> H(P1)+H(S2)^2
      -> H(P2)+H(Z) -> H(T_w) -> 0.                      (16)

Its kernels are the explicit path-carrier Z_d and then the graph of
R1. Minimality of (16) is not needed here.

First H(R1) is not projective: (11) is a minimal projective cover,
but its kernel has the nonzero summand H(T_w)^n by (15). If H(T_w)
had finite projective dimension t, (16) would force H(R1) to have
finite projective dimension. Since H(R1) is nonprojective, necessarily
t>=3 and pd H(R1)=t-2. On the other hand (11) and (15) imply

    t <= pd Omega H(R1) = pd H(R1)-1 = t-3,

a contradiction. Hence H(T_w), H(R1), and the algebra Lambda have
infinite projective/global dimension. Equation (6) also gives
pd(s_Z)=infinity.

The argument holds for every positive m in this specific full-cut
tower construction. At m=d-4 it closes the newly retained-S2
negative-unit source. It does not transfer a singularity verdict from
the preceding generator; it uses the new full approximations (9)
and (16) and the actual natural splitting (15).

Source provenance: frozen scratch SHA256 `64a12594e161dfbe88c7c0b06c9f3d42edb712420620d43380a2da53c4b96209` before date, link, and record normalization.
