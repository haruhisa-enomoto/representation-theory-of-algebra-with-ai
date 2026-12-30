# Finite regular injective dimension and Wakamatsu rank transfer

Date: 2026-09-17T15:09:12+09:00
Agent: /root
Status: proved/agent for the transfers and dimension-two calculation; no independent audit or certified novelty
Scope: finite modules over Artin algebras, preserving each fixed commutative artinian base

## A rank implication in every finite dimension

Universal PIC restricted to Wakamatsu modules of finite projective
dimension implies PIC for every algebra with finite injective dimension
on at least one regular side. No finite pd of the original Wakamatsu
module is required, and no Gorenstein symmetry assumption is used.

More precisely, for each d>=0,

    PIC_(pd<=d),all
      => PIC on every A with id(A_A)<=d or id(_A A)<=d.       (1)

Thus the earlier finite-pd PIC question controls, in particular, PIC
over all Iwanaga--Gorenstein algebras. At d=2, this reduces the rank
question to the still-open PIC_(pd<=2) implication from universal ARC.
It does not prove that implication or its reverse.

## The two endomorphism-side bounds

Let T_A be Wakamatsu tilting and Gamma=End_A(T), with composition as
multiplication. Wakamatsu duality makes _Gamma T Wakamatsu tilting,
gives the natural equality End_Gamma(T)=A^op, and gives

    |Gamma|=|T_A|,              |_Gamma T|=|A|.              (2)

There are independent bounds

    pd(_Gamma T) <= id(A_A),
    id(_Gamma T) <= id(_A A),                               (3)

whenever the respective right side is finite. The finite sides in (3)
must not be exchanged.

For the first bound, put r=id(A_A). Take a proper T-coresolution

    0 -> K_j -> T_j -> K_(j+1) -> 0,
    K_0=A, T_j in add(T), Ext_A^{>0}(K_j,T)=0.

The first r sequences and properness give

    Ext_A^1(K_(r+1),K_r)
      = Ext_A^(r+1)(K_(r+1),A)=0.

The sequence at r splits. Hence K_r belongs to add(T), and A has a
proper T-coresolution of length at most r. Applying Hom_A(-,T)
gives a projective left Gamma-resolution of T of length at most r.
This is the splitting mechanism of Mantese--Reiten, Proposition 4.4(ii);
finite pd of T is unnecessary for the finite-coresolution conclusion.

For the second bound, put s=id(_A A)=pd(DA_A). Self-duality of the
Wakamatsu property supplies a proper T-resolution of DA. Write it as

    0 -> L_(j+1) -> U_j -> L_j -> 0,
    L_0=DA, U_j in add(T), Ext_A^{>0}(T,L_j)=0.

Using the fixed target L_(s+1), dimension shifting through the first
s sequences gives

    Ext_A^1(L_s,L_(s+1))
      = Ext_A^(s+1)(DA,L_(s+1))=0.

Thus L_s is in add(T). Applying Hom_A(T,-) to the resulting finite
proper resolution gives a projective right Gamma-resolution of
Hom_A(T,DA). The natural dual-Hom isomorphism identifies this module
with D(_Gamma T). Explicitly, a functional ell:T->E_R corresponds to
t |-> [a |-> ell(ta)] in Hom_A(T,DA), and precomposition is the right
Gamma action on DT. Duality proves the second bound in (3).

For (2), Hom_A(T,-) identifies add(T_A) with right Gamma-projectives.
The natural double centralizer similarly identifies add(_Gamma T)
with left A^op-projectives. Both are Krull--Schmidt equivalences, so
the counts hold without splitting or algebraic-closure hypotheses.

If id(A_A)<=d, apply PIC_(pd<=d),all to _Gamma T, or equivalently to
right Gamma^op-modules. Equations (2)--(3) give |A|=|T_A|. If instead
id(_A A)<=d, apply the same argument to DT over A^op; duality preserves
the relevant summand counts. This proves (1).

## A smaller sufficient test for IGWTC

If A is d-Iwanaga--Gorenstein, (3) makes _Gamma T a Wakamatsu module
with both pd and id at most d. Consequently

    WTC restricted to modules with both pd and id finite
      => IGWTC.                                             (4)

There is a bounded version: WTC for modules with both dimensions <=d
implies that all Wakamatsu modules over d-Iwanaga--Gorenstein algebras
are tilting. This retains the universal quantifier on the endomorphism
algebra; Gamma is not assumed Gorenstein.

Indeed the hypothesis makes _Gamma T tilting. A finite proper
add(_Gamma T)-coresolution of Gamma, after Hom_Gamma(-,T), gives a
finite projective right A-resolution of T. The first half of (3)'s
proof already gives a finite T-coresolution of A. Thus T_A is tilting.

The same mechanism gives the following equivalent formulations of
IGWTC at universal scope:

- every Wakamatsu module over an Iwanaga--Gorenstein algebra is tilting;
- End_A(T) is Iwanaga--Gorenstein for every such pair (A,T);
- findim of finite LEFT End_A(T)-modules is finite for every such pair.

The second implies the third. For the third-to-first implication,
_Gamma T has finite pd by (3), so finite left findim makes it tilting
(the standard FDC-to-WTC splitting), and the preceding argument applies.
For first-to-second, T_A tilting and (3) imply that _Gamma T is
tilting: apply Hom_A(-,T) to a finite projective resolution of T to
obtain its proper coresolution of Gamma. Since _Gamma T has finite
id by (3), this finite coresolution gives id(_Gamma Gamma)<infinity.
Also T_A has finite id, since A is Iwanaga--Gorenstein and T has finite
pd; the finite proper T-resolution of DA then makes T cotilting.
Apply the preceding argument to the tilting module DT over A^op,
whose endomorphism algebra is Gamma^op, to get id(Gamma_Gamma)<infinity.
These are equivalent-strength formulations,
not a proof of IGWTC or of FDC on the displayed endomorphism algebras.

## Exact obstruction in dimension two

Let id(A_A)<=2 and M be self-orthogonal. Put E=Ext_A^2(M,A), a left
A-module, and choose projective presentations

    0 -> K -> P_0 -> M -> 0,
    0 -> L -> P_1 -> K -> 0.

Then

    Ext_A^{>0}(L,A)=0,
    Ext_A^{>=2}(L,L)=0,
    Ext_A^1(L,L) = M tensor_A E                            (5)

as modules over the artinian base. In particular, under ARC(A),

    pd M<infinity  <=>  M tensor_A Ext_A^2(M,A)=0.           (6)

The finite value is at most two. This isolates the missing first
self-extension; it does not prove its vanishing for Wakamatsu modules.

To verify (5), dimension shifting gives Ext_A^i(K,K)=0 for i>=2 and
Ext_A^1(K,K)=Ext_A^2(M,P_0). Applying Hom_A(K,-) to the second
sequence yields

    Ext_A^1(L,L)
      = coker[Ext_A^1(K,P_1) -> Ext_A^1(K,K)].

Under the first sequence's natural identifications this is
coker[Ext_A^2(M,P_1)->Ext_A^2(M,P_0)], where the map is induced by
P_1->K->P_0. For finite projective P, Ext_A^2(M,P)=P tensor_A E.
Right exactness of tensor therefore identifies the cokernel with
M tensor_A E. Higher self-Ext and all regular Ext of L vanish by
the same two short exact sequences and id(A_A)<=2. If the tensor
vanishes, ARC makes L projective. Conversely a finite-pd M has pd<=2
by top-Ext detection against A, so L is projective and the tensor is zero.

## Attribution correction concerning dimension one

The preceding [dimension-one note](2026-09-17-145151-arc-boundedness-and-symmetry-in-self-injective-dimension-one.md)
correctly proves conditional rank implications. Its presentation of
Gorenstein symmetry as an additional ARC consequence needs qualification:
id(A_A)<=1 already implies id(_A A)<=1 without ARC.

This was recorded earlier in [gorenstein-symmetry-proof:1](../../gorenstein-symmetry-proof/CLAIMS.md),
with a [complete proof](../../gorenstein-symmetry-proof/notes/2026-07-24-110711-gsc-holds-at-injective-dimension-one.md).
The argument works over Artin algebras: DA has pd<=1 on the opposite
module side, is self-orthogonal, and already has |A| summand types.
Bongartz completion therefore adds no new types. Its finite injective
coresolution of the opposite regular module gives the missing id<=1.
No ARC assumption enters. Huang, *Generalized tilting modules with
finite injective dimension*, arXiv:math/0602572v3, source/arxiv-source.tex,
lines 120--122, explicitly recalls this regular-module symmetry and
refers to Auslander--Reiten, *Applications of contravariantly finite
subcategories*, Adv. Math. 86 (1991), p. 121.

Thus the symmetry implication is redundant, not new progress toward GSC.
The fixed ARC/BC/PIC/MSOC equivalences and their universal restricted
strength remain unchanged. No unrestricted Wakamatsu-module assertion
from Huang's paper is used here.

## Sources and canonical implications

The local catalog preceded focused public discovery. Enomoto,
*Maximal self-orthogonal modules and a new generalization of tilting
modules*, arXiv:2301.13498v2, source/arxiv-source.tex, lines 392--454,
supplies proper (co)resolutions and both Wakamatsu dualities. Lines
813--840 give the finite-resolution splitting used above; the argument
only needs the explicitly stated proper resolution and finite pd of
its endpoint, not representation-finiteness. Mantese--Reiten,
*Wakamatsu tilting modules*, J. Algebra 278 (2004), 532--552,
Proposition 4.4(ii), supplies the finite-coresolution mechanism, also
reproved here. These standard mechanisms are not claimed as new.
No exact source match or exhaustive novelty audit for the displayed
implication package was completed.

Extend claim 20 with (1), (3), (4) and the endomorphism reformulations.
Keep the degree-two tensor calculation in this evidence note. Correct
the dimension-one GSC attribution in claim 22, the maps and the previous
note by an explicit link to this correction. No new claim number is
needed. No manuscript, computation or data/ file is involved.
