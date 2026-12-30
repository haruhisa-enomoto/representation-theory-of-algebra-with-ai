# An exact four-shift square over the JS coefficient algebra

Date: 2026-10-27 14:26:49 JST
Agent: `/root/dg_realization` supplied
the four-shift square and its Yoneda cancellation; `/root/canonical_engineering`
constructed the strict free resolution and native presentation below.
New arguments are `proved/agent`, without independent audit or owner
checking. This is an actual module construction, not an ARC witness.

## Inputs and the strict presentation

Use the Gorenstein algebra G_alpha of dimension twelve and modules
U_s=U_(alpha^s) from [the bounded-fiber calculation](2026-10-27-142129-bounded-fiber-extensions-and-isotypic-lifts.md). Their
complete resolution matrices are

    D(c)=[[g1,c*g3],[g4,g2]].

Write Q=g2*g5, sigma=g1*g2*g5, and H=diag(Q,0). The relations give

    D(c)*H=H*D(d)=diag(sigma,0) for every c,d.                  (1)

Independently use the coefficient algebra

    B_beta=k[v,x,y,z]/(v^2,z^2,xy,vx+beta*xz,
                       vy+yz,vx+y^2,vy-x^2).

The parameters alpha and beta may be different. We retain the
infinite-order hypotheses of the source inputs. Let R=G_alpha tensor B_beta,
a commutative local algebra of dimension96 and type3.

For every integer n define an 8-by-8 matrix T_n over R, in four blocks
of size two, as follows. Its diagonal blocks, numbered s=0,1,2,3, are

    (T_n)_(s,s)=D(alpha^(s+n-1)).

Its only off-diagonal blocks, in target-row/source-column notation, are

    (T_n)_(1,0)=(-1)^n*v*I,
    (T_n)_(2,0)=(-1)^n*x*H,
    (T_n)_(3,1)=(-1)^n*beta^(-1)*x*H,
    (T_n)_(3,2)=(-1)^n*z*I.                                  (2)

Define M=coker T_1.

These matrices satisfy T_(n-1)*T_n=0 for every integer n. On the
diagonal this is the source complete complex. The two paths in a
single off-diagonal block cancel because of the alternating sign;
for I the relevant diagonal matrices agree, and for H use (1).
The only remaining two-off-diagonal path is the block (3,0). It is

    -(beta^(-1)*v*x+x*z)*H=0                                  (3)

by the defining relation of B_beta. Thus no additional correction is
needed at the free-resolution level. Passing to generator action
matrices incorporates the bar-cocycle correction automatically.

## Exactness, coefficient freeness and regular-target vanishing

Filter the bi-infinite complex of free R-modules defined by T_n by
powers of the coefficient radical m_B. The associated graded complex
is the direct sum of the four source complete resolutions, tensored
over k with gr B. It is exact. The filtration has three steps, so
lifting cycles through these steps proves exactness of the whole
complex, in every degree. The same argument for its R-dual uses the
dual exactness of the source complete resolutions and proves that
the dual complex is exact too. Consequently M is totally reflexive;
in particular

    Ext_R^i(M,R)=0 for all i>0.                               (4)

Apply the same filtration to the nonnegative truncation ending at
R^8. Its associated graded homology is concentrated in degree zero,
where it is

    gr B tensor_k (U_0 plus U_1 plus U_2 plus U_3).

Thus M is B-free of rank48 and has length384. More concretely, lift
a basis of the four fiber modules to M. It generates M over B by
Nakayama, while the preceding filtered homology calculation gives
dimension 8*48, making the resulting map B^48->M an isomorphism.

Every entry of every T_n is in the radical of R. The resulting
resolution is minimal, and every Betti number of M is eight. In
particular the top of M has dimension eight; a free R-module of
length384 would have rank and top dimension four. Hence M is nonfree.

The construction realizes the proposed first-order classes: reduction
modulo m_B^2 gives the A_0,A_2 and B_0,B_1 directions with coefficients
v,z,x,beta^(-1)*x, up to the common harmless sign chosen in (2).
The two paths cancel by the exact Yoneda relation B_1*A_0=A_2*B_0.

## Gradings and the surviving self-Ext obstruction

Give all nine ring variables degree one and the four pairs of free
generators the degree offsets `(0,0,-2,-2)`. Then T_n is homogeneous
between free modules whose generator degrees have all increased by n.
The module M therefore has an explicit grading, although its minimal
generators are in two different degrees. This is why it evades the
single isotypic-fiber grading argument.

There is also the usual radical filtration with all eight top generators
placed in degree zero. Removing the cubic x*H blocks from (2) gives
its linear initial complex, retaining the v*I and z*I blocks. Filtering
that complex by m_B proves exactness as above. The filtered comparison
therefore gives

    H_(gr_rad M)(t)=8*H_R(t)/(1+t)
                  =8+64*t+160*t^2+128*t^3+24*t^4.             (5)

[The separate constructing argument](2026-10-27-142810-exceptional-diagrams-and-surviving-self-ext-tails.md) of `/root/dg_realization` supplies
the all-degree obstruction for this square:

    dim_k Ext_R^n(M,M)=448 for every n>=6.                     (6)

That argument and its precise provenance belong to that agent's
`bounded-coupling/return.md`; this is a new theoretical calculation,
not native finite computation. No independent audit was undertaken
here. Therefore the exact construction (2) is not an ARC counterexample,
and a large first-self-Ext calculation is unnecessary for deciding it.

## Native finite construction

`experiments/commutative-auslander-reiten/js_four_shift_square.py` constructs R over Q at alpha=beta=2 from its nine commuting
generators and quadratic relations using qpa-rust 0.2.1. It evaluates
T_0,T_1,T_2 in that native quotient and checks the two products T_0*T_1
and T_1*T_2 are zero. It constructs M as a native cokernel in R^8.
To check coefficient freeness, it uses the twelve explicit fiber basis
words in each of the four summands and the eight coefficient basis
elements `1,v,x,y,z,vx,vy,vz`, then checks the resulting 384-by-384
basis map is an isomorphism with native QPA.

The native output is R dimension96 with layers `(1,9,28,36,19,3)`
and socle dimension3; M dimension384 with layers `(8,64,160,128,24)`,
top dimension8 and socle dimension24; coefficient rank48 with basis
map rank384. The input matrices themselves and these results are
recorded in the [finite computation manifest](../../../results/commutative-auslander-reiten/js-four-shift-square.md). This finite scope is Q, alpha=beta=2.
Equations (1)--(4) give the all-degree and parameter-uniform proofs
separately.

The standalone program reads no source paper and imports no experiment.
Its `--verify PATH` mode reconstructs the native ring and module from
the encoded parameter inputs, compares all three saved matrix fields,
rechecks the two zero products and coefficient freeness, and compares
every saved mathematical result. Its engine-version field records
provenance rather than imposing a version/hash gate. Exact replay
commands and outcomes are in that manifest.

## Canonical implications

This supplies a fully specified nonfree, totally reflexive module over a
non-Gorenstein commutative Artinian ring, with a minimal complete resolution
of constant rank eight. Its positive self-Ext tail is nonzero, so it does
not resolve ARC. The general exceptional-diagram obstruction explains
which ingredient must change in a further construction.
