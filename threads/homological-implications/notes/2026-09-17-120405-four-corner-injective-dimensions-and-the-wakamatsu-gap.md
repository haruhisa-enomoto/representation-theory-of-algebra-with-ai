# Self-injective dimensions of the four-corner Wakamatsu algebra

Date: 2026-09-17T12:04:05+09:00
Agent: /root
Status: proved/agent; constructing-agent check, no independent audit
Scope: Artin algebras over each fixed commutative artinian base R

## Result and its role

Let T be a finite Wakamatsu tilting right A-module and
Gamma=End_A(T). Use the natural bimodule _Gamma T_A and standard
Artin duality D. For the square-zero algebra of claim 177,

                 [ Gamma   T    0    0  ]
    Lambda   =   [   0     A   DA    0  ],
                 [   0     0    A   DT  ]
                 [ D Gamma 0    0   Gamma]

all products of two off-diagonal elements being zero, the following
equalities hold, including infinity:

    id(Lambda_Lambda) = max{ id(T_A), pd(_Gamma T) },       (1)
    id(_Lambda Lambda) = max{ id(_Gamma T), pd(T_A) }.     (2)

Thus GSC for this particular Lambda implies

    [pd(T_A)<infinity and id(_Gamma T)<infinity]
      iff [pd(_Gamma T)<infinity and id(T_A)<infinity].    (3)

In either finite case T is a classical tilting bimodule. In particular,
GSC universally implies WTC restricted to modules for which the
injective dimension on the endomorphism-ring side is finite. This
restricted WTC assertion is itself universally equivalent to GSC.

This is a reusable calculation for the new transfer, and an
equivalent-strength restriction of WTC. It is not a new implication
between the unrestricted named conjectures, nor a resolution of the
proposal (ARC_all and GSC_all)=>WTC_all. No publication novelty is
claimed for the restricted formulation.

## The corner adjunction detects the exact injective dimension

Let B be an Artin algebra, e an idempotent, and C=eBe. For right
modules write R_e(Y)=Hom_C(Be,Y). Suppose
Ext_C^{>0}(Be,Y)=0. The ordinary injective-resolution argument in
[the transfer proof](2026-09-17-112426-four-corner-transfer-arc-msoc-equivalence.md)
gives, for every finite right B-module Z,

    Ext_B^i(Z,R_e(Y)) = Ext_C^i(Ze,Y),  i>=0.             (4)

Consequently id_B R_e(Y)<=id_C Y. If every finite right C-module
occurs as Ze for some finite Z, the reverse inequality follows by
testing (4) on those modules. For each diagonal corner in Lambda,
the projection Lambda->C is a unital algebra homomorphism, since
the off-diagonal ideal has square zero. Inflation along this
projection realizes every C-module at that corner. Hence

    id_Lambda R_e(Y)=id_C Y.                            (5)

The same argument for left modules uses

    L_e(Y)=Hom_C(eB,Y),

right adjoint to Z |-> eZ, and the condition
Ext_C^{>0}(eB,Y)=0, with Ext now in left C-modules. These
equalities include infinite injective dimension: finite modules
detect each nonzero term of a minimal injective resolution over
an Artin algebra.

## Right projectives

Number the corners 0,1,2,3 and put P_i=e_i Lambda. The transfer
proof checks the following isomorphisms as right Lambda-modules:

    P_0 = Hom_A(Lambda e_1,T),
    P_1 = D(Lambda e_2),
    P_2 = Hom_(Gamma^op)(Lambda e_3,DT),
    P_3 = D(Lambda e_0).

The notation Hom_(Gamma^op) here means homomorphisms of right
Gamma-modules. P_1 and P_3 are injective. For P_0, the corner
module Lambda e_1 is T direct_sum A as a right A-module, so
Wakamatsu self-orthogonality verifies the acyclicity in (4).
For P_2, Lambda e_3 is DT direct_sum Gamma as a right
Gamma-module. Wakamatsu self-duality gives
Ext_(Gamma^op)^{>0}(DT,DT)=0 and the natural identification
End_(Gamma^op)(DT)=A, which identifies the coinduced module
with P_2. Formula (5) therefore gives

    id(P_0)=id(T_A),
    id(P_2)=id((DT)_Gamma)=pd(_Gamma T).

Taking the maximum over the four projective rows proves (1).

## Left projectives

Put Q_i=Lambda e_i. Their components, ordered by the four rows, are

    Q_0=(Gamma,0,0,D Gamma),
    Q_1=(T,A,0,0),
    Q_2=(0,DA,A,0),
    Q_3=(0,0,DT,Gamma).

There are isomorphisms of left Lambda-modules

    Q_0 = D(e_3 Lambda),
    Q_2 = D(e_1 Lambda),
    Q_1 = Hom_Gamma(e_0 Lambda,T),
    Q_3 = Hom_A(e_2 Lambda,DT).                         (6)

Both Hom expressions in (6) use left modules. For Q_1 the
corner-1 component is Hom_Gamma(T,T)=A^op. As a left A-module
under precomposition by the right A-action on T, this is the
regular left A-module: identifying b with right multiplication
r_b, the action of a sends r_b to r_b r_a=r_(ab). Thus this
identification has exactly the action in Q_1, not the opposite
action. The off-diagonal action is the natural multiplication
T tensor_A A->T. The analogous bidual calculation gives Q_3,
using End_A(_A DT)=Gamma^op and its natural left Gamma action.

Q_0 and Q_2 are injective. The left Gamma-module e_0 Lambda
is Gamma direct_sum T, and the left A-module e_2 Lambda is
A direct_sum DT. The acyclicity conditions are respectively
Ext_Gamma^{>0}(T,T)=0 and Ext_A^{>0}(DT,DT)=0, both supplied
by Wakamatsu self-duality. The left form of (5) now yields

    id(Q_1)=id(_Gamma T),
    id(Q_3)=id(_A DT)=pd(T_A).

This proves (2), including the claimed sides and infinite values.

## The restricted GSC--WTC equivalence

Fix the base R. Consider the assertion:

    For every A and every finite Wakamatsu tilting right A-module T,
    if pd(T_A) and id(_End_A(T) T) are finite, then T is tilting. (7)

Assuming universal GSC, (2) is finite for any input to (7).
GSC applied to Lambda makes (1) finite, so pd(_Gamma T) is
finite as well. The classical two-sided finite-projective-dimension
criterion for a Wakamatsu bimodule implies that T is tilting.

For completeness, the coresolution explanation of that criterion
is short. Apply Hom_A(-,T) to a proper add(T)-coresolution of A.
This is a projective resolution of _Gamma T. If its projective
dimension is m, the m-th syzygy is projective. Wakamatsu duality
between the proper coresolution categories identifies this syzygy
with Hom_A(K_m,T) and reflects projectivity to K_m in add(T).
The coresolution therefore terminates after finitely many terms.
Together with pd(T_A)<infinity, this is classical tilting. These
are the same Wakamatsu duality facts source-matched in claim 177.

Conversely suppose (7). For an arbitrary A with
id(_A A)<infinity take T=D(_A A), as a right A-module.
It is an injective cogenerator and hence Wakamatsu tilting.
Its natural endomorphism algebra is Gamma=A, and

    pd(T_A)=id(_A A)<infinity,
    id(_Gamma T)=id(_A DA)=0.

Assertion (7) makes DA a tilting right A-module. A finite
tilting coresolution of A dualizes to a finite projective
resolution of _A DA, since its terms T_i belong to add(DA)
and hence D(T_i) belongs to add(_A A). Therefore

    pd(_A DA)=id(A_A)<infinity.

Thus id(_A A)<infinity implies id(A_A)<infinity. Applying this
to opposite algebras gives GSC.

## What this does and does not add to the map

The unrestricted named implications now obtained by formal closure
from claim 177 are

    PIC_all => MSOC_all,
    WTC_all => MSOC_all,
    FDC_all => S-tau_all => SNC_all => MSOC_all,
    MSOC_all <=> wMSOC_all <=> ARC_all <=> C_all,

at the scopes recorded for the prerequisite arrows. These were
already stated in the transfer note; they are not separate new proofs.

The equalities (1)--(2) give a precise boundary for applying GSC
to this Lambda. In the unrestricted WTC problem only pd(T_A)
is known to be finite. To make the left side of (2) finite one
still needs id(_Gamma T)<infinity. MSOC has not supplied this
condition. This is an obstruction to this particular application,
not a theorem excluding other algebra constructions.

The alternative attempt to use maximal self-orthogonality on
late regular Wakamatsu tails returns to claim 103: for
d=pd(T_A), late tails have both mixed Ext groups with T equal
to zero and self-Ext vanishing in degrees at least d. Their
positive self-Ext groups stabilize, and degrees 1,...,d-1 can
remain. MSOC applies if all those groups vanish, but that
vanishing has not been proved. Claims 103--106 already record
the stronger tail results and particular extension obstructions.
They are not new results of this investigation.

A blanket completion assertion cannot fill this gap: Liu--Zhou,
*A negative answer to Complement Question for presilting complexes*,
[arXiv:2302.12502](https://arxiv.org/abs/2302.12502),
[published article](https://doi.org/10.1016/j.jalgebra.2024.12.020),
exhibits a presilting complex over a finite-dimensional algebra
which is not a summand of a silting complex. This is a limit on
a general completion shortcut, not a Wakamatsu counterexample.

The local reference catalog was checked before public searches
for Wakamatsu modules, endomorphism-ring injective dimension,
and Gorenstein symmetry. The targeted search did not certify
novelty of (7). The proof above relies on the explicitly checked
corner formulas and the classical Wakamatsu facts identified in
claim 177, not on a newly discovered literature theorem.

## Canonical implications

Extend claim 177 by the two exact self-injective-dimension
formulas, retaining proved/agent status and the absence of an
independent audit. Preserve (7) in this evidence note as a
restricted, equivalent-strength consequence rather than adding
a new unrestricted conjecture arrow to the catalog. The second
attack proposal (ARC_all and GSC_all)=>WTC_all remains open.
No manuscript edit, computation, or data output is part of this
checkpoint.
