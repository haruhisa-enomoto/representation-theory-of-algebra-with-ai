# Wakamatsu cycles and an ordinary Gorenstein-symmetry transfer

Date: 2026-09-17T12:18:56+09:00
Agent: /root
Status: proved/agent; no independent audit or certified novelty claim
Scope: Artin algebras over each fixed commutative artinian base R

## The transfer

Let A_0,...,A_(n-1) be Artin R-algebras, with indices taken modulo
n, and let

    _A_(i+1) T_i _A_i

be finite faithfully balanced Wakamatsu tilting bimodules. In particular,
the natural action identifies A_(i+1) with End_(A_i)(T_i), the opposite
action gives the other double-centralizer isomorphism, and T_i is
self-orthogonal on both sides. Put E=product_i A_i and let C be the
E-bimodule with components

    e_i C e_(i+1) = DT_i,

and all other components zero. Here D is standard Artin duality. For
n=1 this means simply C=DT_0 with its two A_0-actions. Define

    B=E direct_sum C,   (a,u)(b,v)=(ab,av+ub),   C^2=0.

Then, including infinity,

    id(B_B) = max_i pd(_A_(i+1) T_i),                  (1)
    id(_B B) = max_i pd(T_i _A_i).                    (2)

Consequently, if all the right projective dimensions are finite and
at least one T_i is not tilting, B is an ordinary finite Artin algebra
with finite left and infinite right self-injective dimension. Thus
universal GSC forces every bimodule in such a finite cycle to be tilting.
The algebra is over the original base. Over a field,

    dim B = sum_i dim A_i + sum_i dim T_i.

This removes the additional injective-dimension hypothesis of the
four-corner transfer whenever a cycle of this kind is available.
It does not assert that an arbitrary finite-pd Wakamatsu bimodule
can be placed in such a cycle.

## Coinduction proof of the dimension formulas

We use a general elementary fact. Let E be an Artin algebra and C
an E-E bimodule such that the natural action maps give

    E = End_(right E)(C),
    E^op = End_(left E)(C),
    Ext_(right E)^{>0}(C,C)=Ext_(left E)^{>0}(C,C)=0.   (3)

For B=E direct_sum C with square-zero multiplication, there is an
isomorphism of right B-modules

    B_B = Hom_(right E)(B,C).                         (4)

Explicitly, (a,u) corresponds to the map

    f_(a,u)(b,v)=ub+av.

This is right E-linear. Every map B_E=E direct_sum C->C has a
unique such expression by the first action isomorphism in (3).
The right B-action on Hom is precomposition with left multiplication.
For x=(c,w), direct calculation gives f_((a,u)x)(b,v)=f_(a,u)(x(b,v)),
so the displayed bijection is B-linear. The left analogue follows
from the other action isomorphism in (3).

Restriction from B to E is exact, so its right adjoint
Hom_(right E)(B,-) sends injectives to injectives. Since
Ext_(right E)^{>0}(B,C)=0 by (3), coinducing an ordinary
injective resolution of C gives an injective resolution of B via (4).
Adjunction therefore yields, for every finite right B-module Z,

    Ext_B^j(Z,B)=Ext_E^j(Res Z,C),  j>=0.              (5)

Hence id(B_B)<=id(C_E). Conversely, every finite right E-module
is the restriction of its inflation along B->E. Such modules test
all degrees in (5), proving the reverse inequality, including infinity.
The same proof on the left gives

    id(B_B)=id(C_E),   id(_B B)=id(_E C).              (6)

For the C in the theorem, each right diagonal block A_(i+1)
supports precisely one summand DT_i. Thus its right endomorphism
ring is the product of End_(right A_(i+1))(DT_i)=A_i, with the
natural left E-action. Cross Hom and cross Ext between distinct
right diagonal blocks vanish. The dual Wakamatsu facts give all
of (3); the left calculation is identical with the indices reversed.
Finally

    id((DT_i)_A_(i+1))=pd(_A_(i+1) T_i),
    id(_A_i DT_i)=pd(T_i _A_i).

Substituting into (6) proves (1)--(2). No derived truncation,
finite-range computation, or unproved exactness of tensor induction
is used.

If the right projective dimensions are finite and GSC holds for B,
then all left projective dimensions are finite by (1)--(2).
The classical two-sided finite-pd criterion for a Wakamatsu
bimodule now makes every T_i tilting. Its coresolution proof is
also given in the [four-corner dimension note](2026-09-17-120405-four-corner-injective-dimensions-and-the-wakamatsu-gap.md):
Hom into T_i turns the proper regular coresolution into a projective
resolution on the other side, and a projective syzygy forces a
finite coresolution by Wakamatsu duality.

## Endomorphism algebras in the same Morita class

Let T be a finite Wakamatsu tilting right A-module and
Gamma=End_A(T), with pd(T_A)=d<infinity. Suppose Gamma is
R-linearly Morita equivalent to A. Choose an invertible Morita
bimodule _A P_Gamma, projective on both sides. Apply the theorem
to the two-edge cycle

    _Gamma T_A,    _A P_Gamma.

The resulting algebra is explicitly

    B = [ A    DT   ],
        [ DP   Gamma]

with zero products between any two off-diagonal elements. Its
dimensions are exactly

    id(_B B)=pd(T_A)=d,
    id(B_B)=pd(_Gamma T).                             (7)

Therefore GSC for this B implies that T is tilting. No finite
injective dimension of T on either side is an additional hypothesis.

If a specified R-algebra isomorphism A->Gamma is available, use it
to regard T as an A-A bimodule. The one-edge version is smaller:

    B=A direct_sum DT,  (DT)^2=0,
    id(_B B)=pd(T_A),  id(B_B)=pd(_A T).               (8)

The left action on T in (8) is the one transported along that
isomorphism. It is not assumed that an abstract endomorphism-ring
isomorphism already agrees with an unspecified bimodule action.

Universally over the fixed base, GSC is equivalent to each of:

1. WTC restricted to End_A(T) R-linearly Morita equivalent to A;
2. WTC restricted to End_A(T) R-algebra isomorphic to A;
3. every finite cycle as above with finite right projective dimensions
   consists of tilting bimodules.

The forward assertions follow from the transfer. Each reverse is
tested on T=D(_A A), for arbitrary A with id(_A A)<infinity.
Then End_A(T)=A naturally, pd(T_A)=id(_A A), and a tilting
coresolution of A by summands of DA gives id(A_A)<infinity.
Opposite algebras give the other direction of GSC. For assertion 3
use a one-edge cycle. These are equivalent-strength restrictions,
not an implication from GSC to unrestricted WTC.

## The direct injective lift has an exact obstruction

There is also a concrete failure in a natural attempted reduction
to the injective WTC tests of claim 174. Keep T_A Wakamatsu and put

    M=A direct_sum T,  H=End_A(M),
    U=Hom_A(M,T),

so _Gamma U_H is a bimodule. As a right H-module, U is projective
because T belongs to add(M). Thus DU is an injective left H-module.

The natural action maps make U faithfully balanced. Indeed,
End_H(U)=End_A(T)=Gamma by the fully faithful functor Hom_A(M,-)
on add(M). Wakamatsu duality on the proper coresolution categories
gives End_Gamma(U)=End_A(M)^op=H^op. As a left Gamma-module,

    U = T direct_sum Gamma.

The only potentially nonzero positive self-Ext of this sum is
Ext_Gamma^{>0}(T,Gamma). The same exact Wakamatsu duality, on
resolving subcategories containing A and T, gives

    Ext_Gamma^j(T,Gamma)=Ext_A^j(T,A),  j>0.           (9)

Consequently the faithfully balanced self-orthogonal criterion gives

    U_H is Wakamatsu tilting
      iff DU is Wakamatsu tilting over H on the left
      iff Ext_A^{>0}(T,A)=0.                          (10)

When pd(T_A)<infinity, the last condition is equivalent to T being
projective: a finite module of positive finite projective dimension
d has Ext_A^d(T,A)!=0, as seen from its last minimal projective
differential. Thus this proposed injective lift already fails the
Wakamatsu condition for every nonprojective finite-pd input. No
assertion about finite projective dimension of DU is needed to
identify the failure.

The relevant literature input for (9) is Enomoto,
*Maximal self-orthogonal modules and a new generalization of tilting
modules*, arXiv:2301.13498v2, source/arxiv-source.tex lines 443--454:
higher Ext agrees with exact-category Ext for resolving subcategories,
and Hom_A(-,T) gives the duality between the two proper coresolution
categories. Both A and T belong to the indicated source category.

## Why adding more regular-dual corners does not close the cycle

For the general input _Gamma T_A, DT is an A-Gamma bimodule.
It supplies one directed edge in the square-zero construction.
To use only duals of finite-right-pd Wakamatsu bimodules, a return
edge or finite return chain is needed. A Morita bimodule P supplies
exactly such an edge in (7).

The automatic return bimodule T gives instead

    [ A    DT   ],
    [ T    Gamma]

with both off-diagonal products zero. Formula (6) now gives

    id(_B B)=max{pd(T_A),id(_Gamma T)},
    id(B_B)=max{pd(_Gamma T),id(T_A)}.

These are the same finiteness costs as in the four-corner host.
More generally, in a cyclic square-zero diagram with vertices
labelled by copies of A and Gamma, suppose the only bimodules
crossing between the two labels are T and DT. Copies of the regular
or regular-dual bimodules may connect vertices with the same label.
Any closed cycle containing DT must also contain T. Applying (6)
to this permutation arrangement of balanced self-orthogonal
bimodules shows that its left self-injective dimension is at least
id(_Gamma T). Therefore inserting any finite number of those
same-label regular-dual corners does not remove this term.

This conclusion is confined to the specified square-zero cyclic
construction. It does not exclude other pairings, other bimodules,
or different changes of algebra. Under ARC and GSC, the unresolved
step is to produce a suitable finite-pd return chain, or a construction
which does not require one. Neither such a chain nor its existence
for arbitrary T has been proved here.

## Literature boundary and proof checks

The local catalog was checked for trivial extensions and semidualizing
modules before public discovery. Minamoto--Yamaura,
*Homological dimension formulas for trivial extension algebras*,
[arXiv:1710.01469v1](https://arxiv.org/abs/1710.01469v1),
source/arxiv-source.tex lines 3120--3151, gives a general criterion
for finite right self-injective dimension of E direct_sum C in terms
of id(C_E) and the derived homothety E->RHom_E(C,C). Under (3),
that homothety is an isomorphism and the other two conditions vanish.
The left version is recorded at lines 3249--3266. Thus the finiteness
mechanism above is a special case of their more general theorem.
The elementary proof here also establishes the exact dimensions and
spells out the Wakamatsu counterexample transfer and Morita case.

Targeted searches did not establish whether the displayed restricted
GSC--WTC equivalences have previously been stated. No publication
novelty is certified. The general dimension mechanism should be
credited to the existing trivial-extension literature, rather than
presented as an entirely new method.

The constructing-agent check verified both natural homothety maps,
the B-linearity of (4), ordinary injective-resolution exactness,
the lower bounds by inflation, all module sides in (7)--(9), and
the DA reverse test. There has been no independent audit or owner
check. No algebra-engine computation or data output was made.

## Canonical implications

Record the finite-cycle counterexample transfer as claim 178, including
the Morita-endomorphism case as a consequence of the same mechanism.
It is not subsumed by the prior finite-injective-dimension restriction:
its additional hypothesis is a return chain, with a projective return
available under Morita equivalence. Preserve the direct injective-lift
obstruction (10) in this evidence note. The full proposal
(ARC_all and GSC_all)=>WTC_all remains open; no unrestricted named
arrow, manuscript edit, or separate campaign is part of this checkpoint.
