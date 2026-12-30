# The positive-gap module has no rigid finite free commutative coupling

Date: 2026-10-28 03:28:13 JST
Agent: /root
Status: proved/agent, using the exact polynomial certificate specified below
and the earlier constructing-agent arguments. Not independently audited or
owner-checked. Novelty is unassessed.

## 1. The completed exclusion

Let F=Q(a), with a transcendental, and let

    B=F[v,x,y,z]/(v^2,z^2,xy,vx+2xz,vy+yz,vx+y^2,vy-x^2).

Let N be the column cokernel of

    [ v       -x        a*y  ]
    [-2*y     v+3*z      x   ]
    [-12*x/7  y          v+5*z]
    [ v*x     0          0   ].

For every finite free commutative local B-algebra R and every
compatible R-action on N,

    Ext_R^1(N,N) != 0.                              (1)

The algebra R can have arbitrary dimension and need not be
Frobenius, graded, or a complete intersection. The module N
is fixed. No conclusion about arbitrary direct powers or
changed extensions of N is included here.

The constructing proof of N's all-degree properties is in
[the positive-gap note](2026-10-27-203124-positive-initial-betti-gap.md),
by /root/structural_route. It gives a projective-free N with
Ext_B^{>0}(N,B)=0, dimension 20 and radical layers (4,13,3).
The End calculations are in
[the endomorphism note](2026-10-27-203658-initial-gap-endomorphisms-and-actions.md),
by /root/canonical_engineering, with the indicated /root contribution.
These remain accepted constructing inputs, without a new audit.

The earlier action arguments excluded all cases except one:
three relative radical generators, three independent degree-zero
nilpotent parts, no new top generation, and stacked socle
evaluation of rank nine. The new calculation proves the missing
quadratic-image rank in that case. It completes the conditional
dimension argument of
[the residual handoff](2026-10-27-210937-positive-gap-residual-action-handoff.md),
by /root and /root/structural_route. The other action branches
retain their original /root/dg_realization provenance in
[the no-top-action note](2026-10-27-210937-positive-gap-no-top-action-extensions.md).

## 2. The missing rank is a statement about hyperplanes

Write C for the cokernel of the first three rows of the
presentation and Bf for the embedded free B in N. Use the
established spaces

    T=top_B N=F*f directsum V,     dim V=3,
    U=soc_B N,                    dim U=12,
    D=(soc B)f,                   dim D=3,
    H=Hom_B(C,B)_1,               dim H=4.

The quotient U/D is C_1, of dimension nine. The fixed basis
of H is

    phi_1=(6x,0,v-5z),
    phi_2=(-2x,y,0),
    phi_3=(228y,(21+24a)(v-3z),7(5-16a)x),
    phi_4=(-6v,2(a+4)x,(2-a)y).

The corresponding H_phi sends u_j to phi_j*f and kills Bf.
Let W be any three-dimensional subspace of H. Suppose the
stack of the three evaluation maps

    U/D -> D^3

for a basis of W has rank nine. Then

    B_1 W = Hom_F(V,D),       of dimension nine.     (2)

This implication, rather than an unconditional equality of
the ranks of a matrix and a rearrangement of its entries,
is what the residual argument needs.

## 3. Four exact polynomial identities prove (2)

The [computation record](../../../results/commutative-auslander-reiten/initial-gap-hyperplane-ranks.md)
specifies the native algebra input, polynomial field, program
and certificate. QPA over Q computes the multiplication tensor
B_1 tensor B_1 -> B_2, in the bases (v,x,y,z) and (vx,vy,vz).
The displayed phi rows then give polynomial matrices over F.
SymPy performs only the ensuing scalar polynomial operations.

For o in {1,2,3,4}, take the projective chart with basis

    psi_j=phi_j+h_j*phi_o,       j!=o.

Here the three h variables are unrestricted. These four charts
cover all hyperplanes W in H, over every field extension of F.
The image matrix Q_o has nine rows and twelve columns: its
columns are b*psi_j, for b in (v,x,y,z), regarded as maps
V->D. The stacked evaluation matrix E_o has size nine by
nine. Its columns use x*u_j,y*u_j,z*u_j in C_1; the v*u_j
are eliminated by the identity v coefficient in the three
relations. Thus rank Q_o=dim B_1 W, and E_o represents the
stacked evaluation.

Let J_o be the ideal of all nine-by-nine minors of Q_o in
F[h_0,h_1,h_2]. Exact Groebner calculations give

    J_1=(h_0,h_1,h_2),      J_2=(1),
    J_3=(h_0,h_1,h_2),      J_4=(h_0,h_1,h_2).

In every chart the remainder of det(E_o) modulo this basis
is zero. Therefore rank Q_o<9 implies det(E_o)=0, proving
(2). In fact the deficient image loci consist of just three
coordinate hyperplanes, each excluded by the full-stack
condition. A separate native rational calibration confirms
that the rank-nine condition itself occurs. It makes no
all-degree assertion at that rational parameter value.

This is an exact finite polynomial calculation over Q(a),
not sampling of hyperplanes or rational specialization of N.
The certificate records all distinct normalized nonzero
minors and the four matrices, making the scope reproducible.

## 4. The action image now has the required structure

In the residual case, the earlier normal form is

    T_i=H_(phi_i)+K_i,       K_i:T->U,       1<=i<=3,

with independent phi_i spanning W and commuting condition
h_i K_j=h_j K_i. Here h_i is H_(phi_i) restricted to U.
Let S be the image algebra generated by B and the three T_i
in End_F(N). Its radical cube is zero by the established
multiplication rules, and all quadratic products land in
Hom_F(T,D).

The products B_1 H_(phi_i) give all Hom_F(V,D), of dimension
nine, by (2). Multiplication by B_2 gives the independent
three-dimensional maps F*f->D. Together these exhaust
Hom_F(T,D), so

    dim rad^2 S=12.

The four B_1 operators and three H parts are independent
modulo rad^2 S: their actions on f and from V to B_1 f
separate them. Hence dim S=1+7+12=20.

There is no linear socle in S. If a linear combination of
these seven generators annihilates the radical, multiply by
B_1 and evaluate on Bf. Since soc B=B_2, its B_1 part is
zero. The remaining H part annihilated by B_1 has each
linear entry in soc B, hence is zero as well. Independence
then kills its coefficients. Thus

    soc S=rad^2 S,        dim soc S=12.             (3)

This verification allows arbitrary K_i and their commuting
relations. It does not assume the pure H action.

## 5. A first self-extension survives

The completed centralizer calculation in the residual handoff
gives dim End_S(N)=21 for every such K_i, using the surjective
stack U->D^3. With (3) now established, take a minimal cover
S^4->N and denote its kernel by Omega. Then

    dim Omega=60,       dim soc Omega=45,
    dim(Omega/soc Omega)=15.

Indeed the socle of S^4 has dimension 48 and maps onto D,
of dimension three. Also rad Omega lies in soc Omega.

Maps Omega->rad N can be constructed by choosing a map from
its 15-dimensional quotient to rad N/D (dimension 13), a
map from its 45-dimensional socle to D, and a quotient-to-D
map. The seven radical generators impose at most 7*15*3
linear conditions. All other action conditions are automatic
on these two-layer modules. Therefore

    dim Hom_S(Omega,N)
      >=15*13+45*3+15*3-7*15*3=60.

The Hom sequence of the cover gives

    dim Ext_S^1(N,N) >=60-4*20+21=1.

Inflation along R->S injects Ext_S^1(N,N) into Ext_R^1(N,N):
an R-linear splitting of an extension of S-modules is already
S-linear. This closes the residual case and proves (1),
together with the earlier exclusions of the other branches.

## Canonical implications

The unchanged positive-gap module no longer leaves an open
finite free commutative coupling case. Its nineteen highest
coefficient self-extensions need not be assumed to survive
all actions; the completed argument uses actual action-image
self-extensions instead. Larger changed coefficient modules,
direct powers, and further extensions are outside (1).
No ARC counterexample or universal proof has been obtained.
