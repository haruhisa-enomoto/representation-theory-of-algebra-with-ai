# Wakamatsu cycle obstructions and a coupled-corner reduction

Date: 2026-10-10T14:09:34+09:00
Agent: assistant (pi; constructing agent)
Status: proved/agent; not independently audited or owner-checked
Scope: finite-dimensional algebras over a field k, finite RIGHT modules unless a side is displayed

The owner authorized an attack on transferring the known Wakamatsu tilting
counterexample to ordinary Gorenstein symmetry. This note tests finite
Wakamatsu cycles, two established algebra-changing lifts, and actual
nonzero Morita-context pairings. It also leaves a precise changed-bridge
construction problem with one infinite regular side already proved.
No GSC counterexample or finite regular side is established.

## 1. The actual input bimodule

Let S be a symmetric algebra with a nonprojective self-orthogonal right
module N. Remove projective summands from N, and put

    G=S direct_sum N,       Gamma=End_S(G),
    W=Hom_S(G,S).

Composition is the multiplication in Gamma. Thus G is a Gamma--S
bimodule and W is an S--Gamma bimodule. The symmetric form identifies
W with DG as a bimodule. Let p in Gamma select the summand S of G;
then

    Gamma p=G,    p Gamma=W,    p Gamma p=S.

The audited source supplies such a pair over
k=F_2(q,H_1,H_2) and extensions, after changing module side. The arguments
below apply over any field admitting such a pair. The input and its
coresolution are recorded in
[the audited consequences](../../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md).
We use that source, rather than auditing its construction again.

The right Gamma-module W is projective-injective and faithfully balanced,
with End_Gamma(W)=S. Applying Hom_S(G,-) to an injective coresolution of G
makes W Wakamatsu tilting. It is not classical tilting. On the other side,
_S W=DG contains a nonprojective summand, so its projective and injective
dimensions over the self-injective S are both infinite.

Write s(A) for the number of simple A-module types, and |T| for the number
of indecomposable summand types of T. If N has r nonprojective types, then

    s(Gamma)=s(S)+r,       |W|=s(S),       r>0.          (1)

In particular W is a rank-deficient, tilting-completable counterexample:
it is a summand of the classical tilting module Gamma_Gamma.

## 2. Two necessary conditions on a finite Wakamatsu cycle

The existing [cycle transfer](../../homological-implications/notes/2026-09-17-121856-wakamatsu-cycles-and-gorenstein-symmetry.md)
uses faithfully balanced Wakamatsu bimodules

    _A_(i+1) T_i _A_i,       i modulo n,

all having finite RIGHT projective dimension. A non-tilting edge gives
an ordinary GSC counterexample by that transfer. The following conditions
are necessary for such a cycle.

### 2.1 No vertex can have finite right finitistic dimension

If findim_R(A_i) is finite, then T_i is classical tilting. For completeness,
write a proper T_i-coresolution as

    K_0=A_i,   0 -> K_j -> T^j -> K_(j+1) -> 0.

All K_j have finite projective dimension. If findim_R(A_i)=d, their
projective dimensions are at most d. Properness gives
Ext_A^{>0}(K_j,T_i)=0. Shifting in the second argument shows

    Ext^1(K_(d+1),K_d)=Ext^(d+1)(K_(d+1),A_i)=0.

Thus K_d is a summand of T^d, giving a finite tilting coresolution.
The endomorphism algebra A_(i+1) is consequently derived equivalent
to A_i and has finite right finitistic dimension too. Iteration around
the cycle makes every edge tilting, a contradiction.

Here we use the usual finiteness invariance of little finitistic
dimension under a bounded tilting equivalence. One can see the relevant
bound directly: images of modules under the equivalence have cohomology
in one fixed interval; a minimal bounded projective representative of a
perfect image cannot extend arbitrarily far to the left, since its exact
left tail resolves a module of projective dimension bounded by findim.
The inverse bounded tilting complex transfers this uniform bound back.
No equality of numerical finitistic dimensions is asserted.

In particular the raw edge W cannot lie in a successful cycle: its next
vertex S is symmetric. More directly, every finite-pd Wakamatsu module
over S is projective, and its first regular embedding splits because S
is injective. It is therefore a progenerator. Every subsequent edge stays
in the Morita class of S and cannot return to Gamma.

### 2.2 Rank loss must be compensated by rank excess

Since End_(A_i)(T_i)=A_(i+1),

    sum_i (|T_i|-s(A_i))
      = sum_i (s(A_(i+1))-s(A_i)) = 0.                 (2)

If one edge has negative defect, another has positive defect. A cycle
containing W would therefore produce a finite-pd self-orthogonal module
with more summand types than its base algebra. This would refute the
still-open finite-pd Boundedness restriction, not merely reuse the known
unrestricted Boundedness counterexample. Its current separate status is
recorded in [that thread](../../boundedness-counterexample/LEDGER.md).
This observation does not allocate work in that other campaign.

More generally, a cycle containing any non-tilting edge cannot have all
its edges tilting-completable. Indeed, completion to a classical tilting
module gives |T_i|<=s(A_i). Equation (2) forces equality at every edge;
a completion with the same number of types has the same additive closure,
so every T_i would already be tilting.

These are obstructions to the finite-cycle route. They do not prove that
every GSC counterexample violates finite-pd Boundedness: a successful
cycle might instead have only rank-neutral non-tilting edges.

## 3. Injective triangular lifts do not remove the finitistic obstruction

Start with any right Wakamatsu module T over A, with E=End_A(T).
Let C be another algebra and let L be a C--A bimodule injective on the
right. Put

    B=[[A,0],[L,C]],       U=jT direct_sum fB,
    jX=(X,0).

The [existing triangular lift](../../homological-implications/notes/2026-09-13-123023-wakamatsu-counterexample-lifts-and-left-right-symmetry.md)
shows that U is Wakamatsu, pd_B U=pd_A T, and U is tilting exactly when
T is. The same proof works with this arbitrary C and injective L.
Its actual endomorphism algebra is

    End_B(U)=[[E,0],[Hom_A(T,L),C]].                   (3)

Indeed Hom_B(fB,jT)=0, whereas Hom_B(jT,fB)=Hom_A(T,L).

For any triangular algebra R=[[E,0],[M,C]],

    findim_R(R) <= findim_R(E)+findim_R(C)+1           (4)

when both terms on the right are finite; no projective-dimension condition
on M is needed. To prove this, restrict a finite projective resolution of
a right R-module (X,Y,u) to its C component. After at most findim_R(C)
syzygies, Y is projective. For projective Y there is a projective
presentation

    0 -> (K,0) -> (P,0) direct_sum (Y tensor_C M,Y)
                  -> (X,Y,u) -> 0,

where P is a projective E-module covering the needed E component.
The kernel has finite projective dimension and
pd_R(K,0)=pd_E K<=findim_R(E). This proves (4).

Consequently any finite iteration of these lifts with finite-right-findim
caps preserves finiteness of the right finitistic dimension of the
ENDOMORPHISM algebra, if it was finite initially. Applied to W, all such
lifts remain excluded from the cycle route. In particular the dual-number
Kasch lift has an end algebra of right finitistic dimension at most one,
even though that end algebra need not be Iwanaga--Gorenstein.
The triangular lifts also preserve the negative rank defect in (1).

## 4. The direct gendo-symmetric lift has a 2-Gorenstein endpoint

There is a different existing lift

    B(A)=End_(T(A))(T(A) direct_sum A),
    T(A)=A direct_sum DA,

with U=(T tensor_A fB(A)) direct_sum eB(A). Its Wakamatsu and pd
properties are in the [gendo-symmetric host note](../../homological-implications/notes/2026-09-18-215655-gendo-symmetric-hosts-for-finitistic-wakamatsu-and-symmetry.md).
For the actual projective module W over Gamma, full faithfulness on
projectives identifies the endpoint as

    End_(B(Gamma))(U)
      = End_(T(Gamma))(T(Gamma) direct_sum W).          (5)

This endpoint has both regular injective dimensions exactly two.

First, the Nakayama functor of Gamma fixes W:

    D Hom_Gamma(W,Gamma) = DG = W.

The first equality uses Hom_Gamma(W,Gamma)=G through the add(G)
identification. Let H=T(Gamma). The induced projective H-module fits in

    0 -> W tensor_Gamma D Gamma -> W tensor_Gamma H
        -> W -> 0.

The kernel is W, and the sequence is a projective cover of the inflated
W. Thus Omega_H W=W. The module W is nonprojective over H: it is
annihilated by D Gamma, whereas every nonzero projective H-summand has
nonzero D Gamma action. Consequently Ext_H^1(W,W) contains the nonzero
stable identity. Mueller's formula gives dominant dimension two to (5).

For the symmetric H, tau W=Omega_H^2 W=W and tau^(-1)W=W stably.
Both relevant relative resolution dimensions are zero with respect to
H direct_sum W. The Chen--Koenig dimension formulas therefore give
right and left injective dimension two. The precise literature input
is Marczinzik, arXiv:1608.04212v2,
`references/items/arxiv/1608.04212v2/source/arxiv-source.tex`, lines
307--320, theorem labelled `theoremchekoe`, quoting Chen--Koenig,
Proposition 3.11. It permits z=0 and gives both formulas.

Thus this direct gendo-symmetric lift also has a finite-findim endpoint,
so it does not close the Wakamatsu cycle. This calculation does not
classify arbitrary interleavings of gendo-symmetric and triangular lifts.

## 5. Change the reverse bridge: one infinite side is automatic

Now keep Gamma, S and the forward Gamma--S bridge G, but permit ANY
finite S--Gamma bimodule V and any compatible Morita-context pairings.
Let

    R=[[Gamma,G],[V,S]],
    mu:G tensor_S V -> Gamma,    nu:V tensor_Gamma G -> S.

Let e and f be the old-Gamma and S idempotents. The usual associativity
conditions are required; the pairings need not be zero.

**Claim.** For every such R,

    id(eR as a right R-module)=id(G_S)=infinity.       (6)

Hence id(R_R)=infinity is built into this entire ordinary family.

Restriction X->Xf has right adjoint Hom_S(Rf,-). Multiplication gives
its actual unit on eR,

    eR -> Hom_S(Rf,G),       x |-> (y |-> xy).

At e this is Gamma->End_S(G), an isomorphism; at f it is
G->Hom_S(S,G), also an isomorphism. Thus the unit is an R-module
isomorphism, regardless of V or the pairings. Moreover

    Ext_S^{>0}(Rf,G)=Ext_S^{>0}(G direct_sum S,G)=0.

Coinducing an S-injective resolution of G therefore gives an actual
R-injective resolution of eR. Adjunction yields

    Ext_R^i(X,eR)=Ext_S^i(Xf,G)                        (7)

for all finite X and all i>=0. Every finite S-module Y occurs as Xf:
use X=Y tensor_S fR, whose f component is Y. Thus (7) proves equality
of injective dimensions in (6), including infinity. The last infinity
uses symmetry of S and the nonprojective summand N of G.

This is stronger than testing the natural reverse bridge. It proves the
infinite side without fixing V. The task in this family is now to make
id(_R R) finite; that task is still open.

A necessary condition is pd(V_Gamma)=infinity. Otherwise restriction
of a finite right R-projective resolution has terms of finite right
Gamma-projective dimension, since Re=Gamma direct_sum V on that side.
Finite left regular injective dimension would in particular make
I_e=D(Re) have finite right R-projective dimension. Its restriction
I_e e=D Gamma would then have finite right Gamma-projective dimension,
contrary to the known infinite left regular injective dimension of Gamma.
Thus every reverse bridge of finite right Gamma-projective dimension
already gives two infinite regular sides, for all compatible pairings.

## 6. All natural reverse pairings give two infinite sides

For V=W, the same argument on the LEFT gives

    Re = Hom_S(fR,W),
    Ext_R^i(X,Re)=Ext_S^i(fX,W),
    id(Re as a left R-module)=id(_S W)=infinity.       (8)

Here End_(_S)(W)=Gamma^op and
Ext_S^{>0}(W direct_sum S,W)=0, by symmetric duality from G.
Restriction on the left is again essentially surjective. Consequently
EVERY compatible pairing on [[Gamma,G],[W,S]] has two infinite regular
injective dimensions. This includes zero pairings, natural evaluation
pairings, and all compatible nonzero perturbations. It is not an appeal
to the source's separate faithful-layer exclusion.

The general pairing problem in Section 5 has an exact description.
The map nu determines an S--Gamma map

    phi:V -> W,        phi(v)(g)=nu(v,g).

The first context identity and the faithful Gamma action on G force

    mu(g,v)=g phi(v) in End_S(G).

The remaining identity is precisely

    v (g phi(v')) = phi(v)(g) v'                     (9)

for every v,v',g. Conversely these formulas and (9) define a context.
If phi is surjective then phi is an isomorphism: for v' in ker(phi),
(9) says that all phi(v)(g) annihilate v'. Evaluation W tensor_Gamma G
onto S is surjective, so ker(phi)=0. Therefore a genuinely changed
reverse bridge must have a nonsurjective pairing map. In particular
one cannot merely append a kernel to the full natural evaluation.

## 7. A finite-side test for a projective reverse bridge

Assume now that _S V is projective and V_Gamma is faithful. In a
symmetric algebra, DV is then projective on the right as well.

The right injective D(Rf) is already projective: it is pR, for the
idempotent p in Section 1. Explicitly the symmetric trace pairing

    pR times Rf -> pRf=S -> k

is nondegenerate on both components, since W=DG. Associativity makes
pR->D(Rf) an R-module isomorphism for every allowed pairing.

The other right injective I_e=D(Re) has f component DV. Induction of
that component gives an actual projective presentation

    0 -> j_e K -> DV tensor_S fR -> I_e -> 0,          (10)
    K=ker(DV tensor_S V -> D Gamma),
    (lambda tensor v)(a)=lambda(va).

At f the middle map is the identity. At e it is the dual of the
faithful action Gamma^op->End_S(V), so is surjective. Its kernel is
supported at e; the notation j_e K denotes this actual R-module. When
the pairings are nonzero, an arbitrary Gamma-module need not inflate
at e, but this particular kernel does.

Since D(_R R)=I_e direct_sum D(Rf), equation (10) gives the exact test

    id(_R R)<infinity  iff  pd_R(j_e K)<infinity.      (11)

Together with (6), a choice satisfying the right side would be a GSC
counterexample. This is a criterion for the displayed family, not a
proof of the vanishing or a reduction of unrestricted WTC to GSC.

### Every faithful external-product reverse bridge is excluded

More generally than the first free choice, let

    V=S tensor_k X,       X a faithful right Gamma-module.

Every compatible context with this bridge has two infinite regular
injective dimensions. If X belongs to add(W), it is projective over
Gamma and the restriction obstruction in Section 5 applies directly.
Otherwise decompose X=I direct_sum J, with I a faithful sum of the
projective-injective types in W and J nonzero. This decomposition exists:
faithfulness embeds Gamma into a finite sum of copies of X, and the
injective summand W splits off that sum; Krull--Schmidt therefore puts
every type in W among the summands of X.

The sub-bimodule S tensor I is faithful on the right, and the quotient
S tensor J is faithful on the left. Apply the
[faithful-layer associativity obstruction](2026-10-09-205300-faithful-bridge-layers-force-zero-morita-pairings.md)
to V. Both pairings must vanish.

For zero pairings, put j_f S=(0,S). There are minimal projective-cover
sequences

    0 -> j_f S -> pR -> j_e W -> 0,
    0 -> j_e V -> fR -> j_f S -> 0.

The kernels are in the radicals, because they are the off-diagonal
components. Thus

    Omega_R^2(j_e W)=j_e V.                           (12)

For any faithful V_Gamma, W belongs to add(V), by the same faithful
embedding and injective splitting argument. If j_e W had finite pd d,
(12) and W in add(V) would force d<=d-2; the cases d<2 are excluded
by the nonzero minimal syzygies. Hence pd_R(j_e W)=infinity.

For V=S tensor X, the domain of the evaluation in (10) is
DS tensor_k DX tensor_k X and the map is

    lambda tensor ell tensor x |->
       [a |-> lambda(1) ell(xa)].

Consequently K has a right Gamma-direct summand

    X^((dim_k S-1) dim_k X).

This is nonzero, since S admits a nonprojective module and dim_k S>1.
It contains every type in W. Hence j_e K has infinite pd by (12),
excluding the finite side in (11).

For the particular first choice V=S tensor_k D Gamma, there is the
sharper formula

    K = (D Gamma)^(dim_k(S) dim_k(Gamma)-1)             (13)

as a right Gamma-module. Identify the evaluation with
lambda tensor a tensor xi |-> lambda(1) a xi. The coordinate with
lambda(1)=1 and a=1 maps identically to D Gamma; subtracting the other
coordinate maps proves (13). No module calculation is left implicit
in the exclusion of this choice.

## 8. What the attack establishes and leaves open

The existing WTC refutation is a concrete input, but it lives in the
rank-deficient, tilting-completable part of WTC. The finite-cycle
construction cannot reuse its original edge, and the tested triangular
and direct gendo-symmetric lifts do not remove that obstruction.
Changing only the pairings on the natural reverse bridge cannot help.

There remains a genuine construction problem, not an owner dependency:
choose a different reverse bridge V satisfying (9), or zero pairings,
so that the actual kernel in (10) has finite pd. The source ensures the
opposite dimension is infinite. Every faithful external-product bridge
fails, by the restriction obstruction or a two-step syzygy recurrence.
Thus this test requires genuinely coupled S and Gamma actions, not just
S tensor X. A bridge may still be free as a LEFT S-module; that property
alone is not excluded. General such actions are not classified here.
Nor do the cycle exclusions rule out a tailored reduction which replaces
the witness or its exact category rather than retaining its rank-deficient
edge.

No QPA operation, numerical search, or new data file was used. All new
arguments are constructing-agent proofs; no independent audit was
commissioned or performed, and no publication novelty is asserted.

## Canonical implications

Record the finite-cycle finitistic and rank conditions, with the two
lift calculations as supporting route boundaries. Record the general
coinduced infinite side and the projective-reverse finite-side test,
including the natural and all faithful external-product reverse-bridge exclusions. Keep GSC open
and preserve the existing finite-host counit route as a separate live
construction. The present owner direction authorizes this WTC-transfer
attack, not replacement of the target or a manuscript edit.
