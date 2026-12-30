# A full four-corner transfer from maximal self-orthogonality to ARC

Date: 2026-09-17T11:24:26+09:00
Agent: /root
Status: proved/agent; constructing-agent proof check, no independent audit
Scope: Artin algebras over each fixed commutative artinian base R; in particular finite-dimensional algebras over each fixed field k

## Theorem

Let T be a Wakamatsu tilting right A-module, and set Gamma=End_A(T),
with multiplication given by composition. There is an explicit Artin
R-algebra Lambda, depending only on (A,T), and a fully faithful functor

    F: mod-A -> mod-Lambda

with the following properties:

1. F(X) is projective if and only if X belongs to add(T).
2. For every finite X and every Y with Ext_A^{>0}(T,Y)=0,

       Ext_Lambda^i(F(X),F(Y)) = Ext_A^i(X,Y)   (i>=0).

3. For every finite X and i>0,

       Ext_Lambda^i(F(X),Lambda) = Ext_A^i(X,T)

   as R-modules.

Consequently, if T direct_sum M is self-orthogonal and M is outside
add(T), then F(M) is a finite nonprojective ordinary ARC witness:

    Ext_Lambda^{>0}(F(M),F(M) direct_sum Lambda)=0.       (1)

In particular ARC_R(Lambda) implies that T is maximal self-orthogonal.
No finite projective dimension, relative resolution of M, comparison
isomorphism, or Tor vanishing is an additional hypothesis.

Universally over Artin R-algebras for each fixed R,

    ARC_all,R <=> MSOC_all,R.                            (2)

The reverse follows by taking T=A. This proves an implication between
open conjectures; it does not prove either conjecture itself. Together
with claim 27 it gives TC2_all,R <=> MSOC_all,R and places MSOC in the
universal Nakayama--Tachikawa equivalence class. This new transfer has
not received an independent proof audit or a certified novelty audit.

## Conventions and the Wakamatsu input

Write D=Hom_R(-,E_R), where E_R is an injective envelope of R/rad R.
It is the standard exact duality on finite R-modules, with the usual
biduality isomorphism. For R=k a field, D is ordinary k-duality.

The natural bimodule is _Gamma T_A. Standard Wakamatsu duality gives

    Ext_A^{>0}(T,T)=0,
    A^op = End_Gamma(T),
    Ext_Gamma^{>0}(T,T)=0.                              (3)

Thus _A(DT)_Gamma satisfies

    A = End_(Gamma^op)(DT),
    Ext_(Gamma^op)^{>0}(DT,DT)=0.                       (4)

The isomorphism in (4) is the natural action of A on DT. This
identification, rather than just an abstract isomorphism of rings,
is used below.

For a source locator, see Enomoto, *Maximal self-orthogonal modules
and a new generalization of tilting modules*, arXiv:2301.13498v2,
source/arxiv-source.tex, lines 443-454: Wakamatsu self-duality and
the duality between the two proper coresolution categories. Applying
the latter to A gives the natural double-centralizer isomorphism in
(3), and the same lemma states that _Gamma T is Wakamatsu tilting.
Chen--Wei, *Wakamatsu's equivalence revisited*, arXiv:1610.09649v1,
source/arxiv-source.tex, lines 355-374, uses the equivalent faithfully
balanced, self-orthogonal bimodule characterization explicitly.

## The finite algebra and the lifted module

Use four diagonal idempotents e_0,e_1,e_2,e_3 and define

                 [ Gamma   T    0    0  ]
    Lambda   =   [   0     A   DA    0  ].              (5)
                 [   0     0    A   DT  ]
                 [ D Gamma 0    0   Gamma]

All products of two off-diagonal elements are declared zero.
Precisely, let E=Gamma x A x A x Gamma and let J be the E-bimodule
with the four indicated off-diagonal components. Then Lambda=E
direct_sum J has multiplication

    (a,u)(b,v)=(ab,av+ub),  J^2=0.

Thus (5) is an associative square-zero extension, not ordinary
matrix multiplication with unspecified pairings. The four bimodules
are _Gamma T_A, _A DA_A, _A DT_Gamma, and _Gamma D Gamma_Gamma.
This is finite over the original R. Over a field,

    dim_k Lambda = 3 dim_k A + 3 dim_k Gamma + 2 dim_k T.

For any right A-module X, put

    F(X)=Hom_A(Lambda e_1,X).

As a four-component right Lambda-module it is

    F(X)=(Hom_A(T,X),X,0,0),                            (6)

with the action along e_0 Lambda e_1=T given by evaluation;
the other off-diagonal actions are zero. The right Gamma action
on Hom_A(T,X) is precomposition.

The functor F is right adjoint to the exact restriction
Z |-> Z e_1. Since F(X)e_1=X, this adjunction already gives

    Hom_Lambda(F(X),F(Y)) = Hom_A(X,Y)                  (7)

for all X,Y. In particular F is fully faithful on all finite modules.

## Injective-resolution form of the corner adjunction

For any finite algebra B and idempotent e, let C=eBe. The right
adjoint to exact restriction Z|->Ze is

    R_e(Y)=Hom_C(Be,Y).

It sends injective C-modules to injective B-modules. If
Ext_C^{>0}(Be,Y)=0, applying R_e to an injective resolution of Y
gives an ordinary injective resolution of R_e(Y). Hence for every
B-module Z and i>=0,

    Ext_B^i(Z,R_e(Y)) = Ext_C^i(Ze,Y).                 (8)

Indeed the complexes computing the two sides are termwise identified
by adjunction. This proof involves only ordinary modules and their
injective resolutions; there is no unbounded-complex truncation.

For e=e_1 in (5), the right A-module Lambda e_1 is T direct_sum A.
Thus Ext_A^{>0}(T,Y)=0 is precisely the needed acyclicity condition.
Taking Z=F(X) proves assertion 2 of the theorem.

## Every projective target is controlled

Let P_i=e_i Lambda. Their four components are

    P_0=(Gamma,T,0,0),
    P_1=(0,A,DA,0),
    P_2=(0,0,A,DT),
    P_3=(D Gamma,0,0,Gamma).                           (9)

First, P_0=F(T), using the natural identification End_A(T)=Gamma.
Since T is self-orthogonal, (8) gives

    Ext_Lambda^i(F(X),P_0)=Ext_A^i(X,T)   (i>=0).       (10)

Second, there are right Lambda-module isomorphisms

    P_1 = D(Lambda e_2),   P_3 = D(Lambda e_0).         (11)

For example Lambda e_2 has components (0,DA,A,0), and its dual
has components (0,A,DA,0), with precisely the action in P_1.
The biduality identifications respect the bimodule actions. Thus
P_1 and P_3 are injective as well as projective, so they contribute
no positive Ext from any source.

Finally apply the other corner adjunction, at e_3. The right
Gamma-module Lambda e_3 is DT direct_sum Gamma. By (4), its
higher Ext into DT vanishes. Moreover (4) identifies

    Hom_(Gamma^op)(Lambda e_3,DT) = (0,0,A,DT)=P_2.    (12)

Under this identification the action along e_2 Lambda e_3=DT
is evaluation, or equivalently the natural left A-action on DT.
Formula (8), now over right Gamma-modules, gives

    Ext_Lambda^i(F(X),P_2)
      = Ext_(Gamma^op)^i(F(X)e_3,DT)=0   (i>=0),      (13)

because F(X)e_3=0. In particular this step uses Ext(DT,DT)=0,
not the unproved Ext(Hom_A(T,X),DT)=0 from the two-corner attempt.

Since Lambda=P_0 direct_sum P_1 direct_sum P_2 direct_sum P_3,
(10)-(13) prove assertion 3, for every X and every i>0.
For a self-orthogonal enlargement T direct_sum M, assertion 2
with X=Y=M proves self-orthogonality of F(M); assertion 3 gives
regular orthogonality. This proves (1) except for nonprojectivity.

## Projectivity detects add(T), with no conjecture used

If X belongs to add(T), then F(X) belongs to add(P_0) and is projective.
Conversely suppose F(X) is projective. The ideal J in (5) is nilpotent,
so every indecomposable projective is associated with a primitive
idempotent of one of the four diagonal algebras. Equivalently every
projective decomposes into summands of the four P_i.

Since F(X)e_2=F(X)e_3=0, no nonzero projective from the e_2 or e_3
corners can occur. A projective coming from the e_1 corner has the form

    Q tensor_A e_1 Lambda = (0,Q,Q tensor_A DA,0),

where Q is a finite projective right A-module. For nonzero Q,
Q tensor_A DA is nonzero: on Q=pA it is pDA=D(Ap), and Ap!=0;
the general case follows by decomposing Q into indecomposables.
Thus that type of projective cannot occur either.

It follows that F(X) belongs to add(P_0). Its e_1-component then
belongs to add(P_0 e_1)=add(T). Since F(X)e_1=X, this proves
assertion 1. No assumption of basicness, splitting, connectedness,
or algebraic closure was used.

## Why the extra corners remove the previous hypotheses

The preceding triangular construction controlled one projective
target but left a comparison map and regular Ext over Gamma to
be supplied. A zero-product context with corners Gamma,A and
off-diagonal modules T,DT replaces those conditions by
Tor_i^Gamma(Hom_A(T,M),T)=0; that vanishing also is not automatic
from anything proved in that attempt.

The algebra (5) uses two extra corners. Its return arrows carry the
regular duals DA and D Gamma. They make P_1 and P_3 injective.
The remaining P_2 is controlled by coinduction from the e_3 corner,
where F(M) is zero. This is why (13) eliminates the previous Tor
condition rather than assuming or renaming it.

An equivalent way to discover the construction is to replace A by
A x Gamma and T by (T,DT). The endomorphism algebra of this latter
module is Gamma x A, isomorphic to A x Gamma by interchanging the
factors. An injective regular dual can then serve as the return
bimodule in a two-by-two zero-product context. Expanding its factors
gives exactly (5). The four-corner proof above verifies the actions
and all projective targets without relying on that heuristic.

## Universal consequences and scope

An MSOC counterexample over A gives the actual finite module (6)
over the actual finite algebra (5), satisfying (1) and not projective.
Thus universal ARC implies universal MSOC over each fixed artinian
base. Taking T=A proves the converse, with no change of algebra.

Combining with the existing map gives

    MSOC_all <=> wMSOC_all <=> ARC_all <=> C_all,
    PIC_all => MSOC_all,
    WTC_all => MSOC_all,
    FDC_all => S-tau_all => SNC_all => MSOC_all,        (14)

at the scopes already recorded for the prerequisite arrows.
The new equivalence itself holds over every fixed artinian base;
in particular it preserves every prescribed field. For C, claim 27
supplies TC2, GNC, AGC and NC at that scope, and GPC at its recorded
field scope. The additional arrows in (14) are formal consequences,
not separate newly constructed transfers.

This proves no fixed-algebra implication ARC_R(A)=>MSOC_R(A):
the hypothesis used for T is ARC_R(Lambda(A,T)). It also does not
prove (ARC_all and GSC_all)=>WTC_all, the second attack proposal.

## Literature search and proof checks

The local catalog was searched before public discovery. The recent
one-point-extension source arXiv:2604.10118v1,
source/4PWT-___2.tex, lines 362-368, assumes the original module
is already projectively Wakamatsu tilting. The Frobenius-extension
source arXiv:2608.30090v1, source/Wakamatsu_tilting.tex,
lines 234-288, proves ascent with an additional perpendicular-class
inclusion or an additive-membership hypothesis. These statements
do not themselves supply the unrestricted transfer above, and are
not used in its proof. Targeted public searches for the ARC/MSOC
converse did not locate a source proving this construction.

The forward-citation helper was run again on arXiv:2301.13498v2.
OpenAlex returned one citing work, Marczinzik's 2024 paper on
self-orthogonal modules over Iwanaga--Gorenstein rings. Semantic
Scholar returned HTTP 429, so the combined citation check remains
incomplete. This is not a certificate of publication novelty.

The constructing-agent check separately verified the multiplication
in (5), all four projective rows, the two injective identifications,
both coinduction identifications, acyclicity on the correct module
sides, and exclusion of e_1-projective summands. The ordinary
injective-resolution argument (8) supplies an all-degree proof;
no finite computation is being extrapolated. No independent audit
or owner check has occurred. No computation or data output was made.

Record validation: the updated claims 19 and 177 pass the structural
audit and the added local links resolve. The catalog-wide strict audit
still reports inherited metadata and entry-length issues: comparison
against HEAD gives 55 baseline diagnostics and 54 after this edit,
with no added diagnostics. Unrelated legacy entries were not rewritten.

## Canonical implications

Record the full transfer and ARC--MSOC equivalence as claim 177 at
proved/agent status. Update the universal branch in claim 19 and
the current implication map, keeping the new evidence status
separate from claim 27's independently audited field theorem.
The first attack proposal is proved at agent level; the second
remains open. Earlier conditional-transfer notes remain valid
historical mechanisms, but their extra hypotheses are no longer
the frontier of the universal ARC=>MSOC attack. No manuscript
editing or publication is part of this checkpoint.
