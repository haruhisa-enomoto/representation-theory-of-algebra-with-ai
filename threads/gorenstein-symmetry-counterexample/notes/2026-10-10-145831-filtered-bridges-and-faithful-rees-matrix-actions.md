# Filtered reverse bridges and faithful Rees matrix actions

Date: 2026-10-10T14:58:31+09:00
Agent: assistant (pi; constructing agent)
Status: proved/agent; not independently audited or owner-checked
Scope: finite-dimensional algebras over k; right modules unless indicated

This attack tries to construct a genuinely coupled reverse bimodule in
the ordinary family of claim80, with one infinite regular side already
forced. The first part excludes finite filtered repairs of faithful
product bridges. The second constructs explicit faithful non-product
bridges using radical-filtered matrices. Those do escape the literal
product class, but all their compatible pairings are forced to vanish,
and a retained tensor factor makes their actual finite-side kernel
have infinite projective dimension.

No GSC counterexample or finite regular side is established.

## 1. Fixed source and the actual test

Use the setup of
[the coupled-corner note](2026-10-10-140934-wakamatsu-cycle-obstructions-and-coupled-corner-reductions.md):

    S symmetric,   G=S direct_sum N,
    N nonprojective and self-orthogonal,
    Gamma=End_S(G),    W=Hom_S(G,S)=DG.

The module W=p Gamma is faithful projective-injective on the right,
and p Gamma p=S. For a finite S--Gamma bimodule V, let

    R=[[Gamma,G],[V,S]]

have any associative Morita-context pairings. Always id(R_R)=infinity.
For _S V projective and V_Gamma faithful, the other regular dimension
is finite precisely when the actual supported right R-module j_e K
has finite pd, where

    K=ker(DV tensor_S V -> D Gamma),
    (ell tensor v)(a)=ell(va).                         (1)

Pairings are described by an S--Gamma map phi:V->W through

    nu(v,g)=phi(v)(g),    mu(g,v)=g phi(v),
    v(g phi(v'))=phi(v)(g)v'.                          (2)

For zero pairings, the exact minimal-cover sequences in the preceding
note give

    Omega_R^2(j_e W)=j_e V.                            (3)

Faithfulness of V_Gamma implies W belongs to add(V): embed Gamma in a
finite sum of copies of V and split the injective summand W. Thus (3)
forces pd_R(j_e W)=infinity. If the kernel in (1) contains every type
of W among its direct summands, the finite-side test fails.

## 2. Filtered product repairs still contain a split faithful piece

Suppose V has a finite filtration by S--Gamma sub-bimodules whose factors
are S tensor_k X_i. Assume the direct sum of the right Gamma-modules
X_i is faithful. The extension data may be nonsplit as bimodules.
Then EVERY compatible Morita-context algebra R has both regular
injective dimensions infinite.

Each filtration factor is free on the left over S. Hence V is free on
the left: its short filtration sequences split as left S-modules.
Faithfulness of the sum of the X_i implies faithfulness of V on the
right, since an element annihilating V annihilates every factor.

Let I be a basic faithful sum of the projective-injective types in W.
The right Gamma-module I belongs to add(direct_sum_i X_i), by the
faithful embedding and injective splitting argument. Every needed type
therefore occurs as a direct summand of at least one X_i.

The bimodule S tensor_k I is projective AND injective over
S tensor_k Gamma^op: both properties hold for the corresponding
external factors. A projective-injective section of a finite filtration
splits off the whole module. Projectivity lifts it from the quotient to
the appropriate filtration step; injectivity splits its inclusion into V.
Extracting the needed types successively gives a bimodule decomposition

    V=(S tensor_k I) direct_sum V_1.                  (4)

Both V and the first summand are free as left S-modules. Krull--Schmidt
cancellation over S makes V_1 free too.

If V_1=0, then V_Gamma is projective, so the finite-pd restriction
obstruction of claim80 gives two infinite sides. If V_1 is nonzero,
the first summand of (4) is faithful on the right and the quotient V_1
is faithful on the left. The
[faithful-layer associativity theorem](2026-10-09-205300-faithful-bridge-layers-force-zero-morita-pairings.md)
forces both pairings to vanish.

In the latter case, the evaluation in (1) is block diagonal with respect
to (4). Its kernel therefore has the right Gamma-direct summand

    DV_1 tensor_S (S tensor_k I) = DV_1 tensor_k I.

This is a nonzero sum of copies of I and contains all types of W.
Equation (3) proves that j_e K has infinite pd. This finishes the
filtered-product exclusion.

The faithfulness hypothesis is on the associated factors, not merely V.
The theorem does not exclude a faithful bimodule whose faithfulness is
created only by its extension data. It also does not exclude every
left-free bimodule.

## 3. A finite faithful non-product bridge from radical weights

To leave the product class, start with a source S_0,G_0,Gamma_0,W_0 of
Section 1. Let J=rad(Gamma_0) and let ell>=2 satisfy

    J^ell=0,    J^(ell-1) nonzero.

Choose a k-basis b_1,...,b_d adapted to the radical filtration. Assign
weight d_i to b_i in J^(d_i) minus J^(d_i+1). For a in Gamma_0 write

    b_i a=sum_j c_ij(a)b_j.

A nonzero c_ij(a) requires d_j>=d_i. If a is in J, it requires
strict inequality. The matrices

    R_t(a)_ij=c_ij(a)t^(d_j-d_i)                      (5)

give a right action of Gamma_0 over k[t]. Products satisfy the algebra
relations because the weights telescope in every matrix product.
Negative exponents never occur. This is a finite Rees-type construction,
not an assumption that Gamma_0 itself is graded.

Fix L>=ell and put F=k[z]/(z^L). Enlarge the symmetric source to

    S=S_0 tensor_k F,
    G=G_0 tensor_k F,
    Gamma=Gamma_0 tensor_k F,
    W=W_0 tensor_k F.

The new G is S plus a nonprojective self-orthogonal module: the Ext
calculation is the old one tensored with the regular F-module.
Its end algebra and projective-injective module are exactly the displayed
Gamma and W. Thus claim80 applies to this enlarged source.

Now use two independent copies t,u of the coefficient variable INSIDE
the bridge, and define

    V=S_0 tensor_k F_t tensor_k k^d tensor_k F_u.       (6)

The left S action is on S_0 and F_t. The right Gamma_0 action on the
basis k^d is (5), using the left coefficient t; the right F action is
multiplication by u in F_u. These actions commute.

The bridge is left S-free of rank dL and right Gamma-faithful. Indeed,
for b=sum_q a_q z^q in Gamma, each matrix entry of its action has the
form

    t^(d_j-d_i) sum_q c_ij(a_q)u^q.

The exponent of t is less than L. Vanishing of every entry forces every
c_ij(a_q)=0 and hence every a_q=0.

This bridge is NOT isomorphic to S tensor_k X for any faithful right
Gamma-module X. Modulo the LEFT variable t, its right Gamma action kills
J tensor F, by the strict inequality after (5). That ideal is nonzero.
But (S tensor X)/t(S tensor X)=S_0 tensor X is right Gamma-faithful.
Thus (6) genuinely changes the two actions; it is not merely a large
product module in a different basis.

## 4. Central separation forces every Rees pairing to vanish

Although the actions in (6) are coupled, they still forbid nonzero
Morita pairings. Write

    H=(u-t)V.

This is an S--Gamma sub-bimodule. On W=W_0 tensor F, the left and right
coefficient variables agree. Consequently any bimodule map phi:V->W
annihilates H.

We first compute a necessary property of its right annihilator:

    ann_Gamma(H) is contained in Gamma z^(L-1).        (7)

If b annihilates H, every entry of (u-t)R_t(b) is zero. Each entry of
R_t(b) has a SINGLE t-degree and is t^h p(u), 0<=h<=ell-1<=L-1.
For h<L-1, the two t-degrees in

    (u-t)t^h p(u)=t^h u p(u)-t^(h+1)p(u)

are independent, so p(u)=0. For h=L-1, vanishing requires
p(u) to be a multiple of u^(L-1). Faithfulness of the weighted regular
matrices then proves (7). If L>ell, the annihilator is actually zero;
(7) also retains the limiting case L=ell.

For compatible pairings, (2) and phi(H)=0 imply

    H mu(G,V)=0.

Therefore mu(G,V) is contained in Gamma z^(L-1), by (7). In particular
mu(G,Vz)=0. The formula mu(g,v)=g phi(v), and the summand S of G, now
force phi(Vz)=0. Apply (2) with v' in Vz. Its left side is zero, so

    nu(V,G) (Vz)=0.

But Vz=V u is a nonzero free LEFT S-module of rank d(L-1). It is
faithful on the left. Hence nu=0, and then phi=mu=0.

Thus every compatible context on the actual non-product bridge (6)
has zero pairings. This uses the independent central actions and the
actual homogeneous matrix entries, not an Euler-class calculation.

## 5. A retained tensor factor forces the finite-side kernel to survive

Set

    Y=F_t tensor_k k^d tensor_k F_u,

so V=S_0 tensor_k Y. The right Gamma action is entirely on Y.
The evaluation domain in (1) identifies with

    DS_0 tensor_k (DY tensor_F Y).

Its map to D Gamma is

    lambda tensor ell tensor y |->
       [a |-> lambda(1) ell(ya)].                     (8)

Consequently K has a right Gamma-direct summand

    ker(DS_0 -> k, lambda |-> lambda(1))
        tensor_k (DY tensor_F Y).                    (9)

The first factor is nonzero: S_0 admits a nonprojective module and has
dimension greater than one. Also Y is left F-free of rank dL. Symmetry
of F makes DY right F-free of the same rank, so

    DY tensor_F Y is isomorphic to Y^(dL)

as a right Gamma-module. Since V_Gamma is a finite sum of copies of Y
and is faithful, W belongs to add(Y). Thus (9) contains every type in W.
All pairings are zero by Section 4, and (3) implies
pd_R(j_e K)=infinity. The Rees family therefore has two infinite
regular injective dimensions at EVERY L>=ell.

The calculation includes the minimally truncated faithful action
L=ell; stopping one step before the faithful-layer argument applies
does not evade the central separation proof.

## 6. Result and boundary

The construction gives finite, explicit, faithful reverse bridges with
left projectivity and genuinely non-product actions, so it reaches past
the earlier external-product classification. It does not reach a finite
regular side. The obstruction is the actual kernel in (1), not merely
nonzero Euler data or failure of a bounded computation.

A further bridge must escape more than product form: filtered repairs
with faithful associated factors are excluded, and the displayed Rees
matrix construction is excluded even with arbitrary compatible pairings.
The proof does not classify all coupled representations, all left-free
bridges, or all sources. In particular, the noncommutative S_0 action
in (6) remains separate from the right Gamma action; a construction
mixing those actions is outside this calculation. No existence of such
a bridge with a finite-side kernel is asserted.

No QPA operation, numerical experiment, or new data file was used.
These are constructing-agent arguments without independent audit or
owner checking. No publication novelty is claimed.

## Canonical implications

Strengthen claim80's product exclusion to finite filtered products whose
associated right Gamma factors are jointly faithful. Preserve the
non-product Rees family and its all-pairing obstruction as evidence for
the remaining coupled-action boundary, rather than as another numerical
milestone. Keep the finite-side test unresolved and the GSC goal active.
