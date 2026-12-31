# Following the injective ARC witness through canonical tilting

Date: 2026-12-31T19:35:20+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent, using the cited symmetric witness. No independent audit or owner check.

Use finite right modules. Let Σ be a finite-dimensional symmetric algebra
with an indecomposable nonprojective M satisfying Ext^{>0}(M,M)=0 and
stable End(M)=k. One may take the symmetric algebra Σ_k and its
augmentation line S_k over any field from
[hexagon:2612.03817v1](https://hexagonmath.org/2612.03817v1),
Theorem C and the endomorphism calculation,
lines 120–127 and 2332–2406, with [witness record](../../auslander-reiten-counterexample/CLAIMS.md#1-an-integral-scalar-arc-witness-over-every-field).

Index the minimal shifts M_i=Ω^(−i)M by **all** integers i, taking
representatives without projective summands. Thus M_0=M and there are
short exact sequences

    0 → M_i → I_i → M_{i+1} → 0

with I_i projective-injective. Put V_i=Σ⊕M_i, B_i=End_Σ(V_i), and
write e_i and f_i for the two projections, in that order. Write D for
k-duality, L_i=B_i/B_i e_i B_i and J_i=D(B_i f_i). For every i the
following hold.

* B_i is a Nakayama and Tachikawa I counterexample. L_i is a scalar
  simple of infinite grade. The canonical tilting modules
  T_{ij}=Hom_Σ(V_i,V_j), j≥i, have endomorphism algebras B_j.
* For p≤i the indecomposable modules

      Y_{p,i}=D Hom_Σ(M_p,V_i) ≅ Ω^{i−p} J_i

  have infinite pd and satisfy id = domdim = i−p as well as
  Ext^{>0}(Y_{p,i},Y_{p,i}⊕B_i)=0. Thus even on **one fixed
  algebra** B_0 over each field, ARC fails in every finite injective
  dimension.
* Under the derived equivalence F_{ij}=RHom_{B_i}(T_{ij},−), for p≤i≤j,

      F_{ij}(Y_{p,i}) ≅ Y_{p,j},     F_{ij}(L_i) ≅ L_j[−(j−i)].

  The first equality is concentrated in degree zero. For j>i the
  second object has its only cohomology in degree j−i.

## The algebras and the tilting modules

Since syzygy is an autoequivalence of the stable category of Σ, each M_i
is indecomposable, nonprojective and self-orthogonal with stable
endomorphism field k. Moreover Ext^a_Σ(M_i,M_j)=0 for a>0 and i≤j
by shifting to Ext^{a+j−i}_Σ(M,M).

We recall why the endomorphism calculation in the source still applies
to these M_i. With V=V_i, B=B_i, e=e_i one has Be≅V, eB≅DV and
DB≅Be⊗_Σ eB by symmetry and the evaluation pairing. The positive Tor
groups for this tensor vanish by duality from Ext^{>0}_Σ(V,V)=0.
Adjunction then gives RHom_B(DB,B)≅RHom_Σ(V,V), concentrated in
degree zero. The functor Hom_Σ(V,−) is fully faithful on all finite
modules. Indeed a map on the Σ-coordinate gives a Σ-map, and evaluation
using the maps Σ→V determines the other coordinate. Applying it to an
injective coresolution of V gives an exact coresolution of B by terms
in add(eB). If B were self-injective, splitting the first inclusion
would put V in add Σ. The quotient B/BeB is the stable endomorphism
ring of M_i and Hom_B(L_i,eB)=D(L_i e)=0 gives infinite grade.
For every other simple U we have Hom_B(U,eB)≠0, so L_i is the only
type having nonprojective injective envelope.

For j>i, applying Hom_Σ(V_i,−) to the chain M_i→I_i→⋯→I_{j−1}→M_j
gives a projective resolution of Hom_Σ(V_i,M_j) of length j−i. Exactness
uses Ext¹_Σ(V_i,M_l)=0 for l≥i. The first term is f_i B_i, and all
intermediate terms belong to add(e_i B_i). The additional summand
Hom_Σ(V_i,Σ) of T_{ij} is e_i B_i. Applying Hom_{B_i}(−,T_{ij}) to
this resolution is applying Hom_Σ(−,V_j) to the original chain, which
is exact by Ext¹_Σ(M_{l+1},V_j)=0 for i≤l<j. Hence T_{ij} is
self-orthogonal. Reading the resolution from its left end also gives
an add(T_{ij})-coresolution of the regular B_i-module after including
the summand e_i B_i. Thus this is a classical tilting module with
endomorphism algebra B_j by full faithfulness. For i=j it is regular.
The usual derived tilting theorem gives F_{ij}.

This realizes the [canonical tilting construction of Chen–Xi](https://arxiv.org/abs/1503.02385v2),
TeX lines 1240–1250, 1460–1475,
up to additive closure in right-module conventions. The successive
projective-injective terms above come from a minimal coresolution of
M_i. Its consecutive differentials between injectives are radical,
and full faithfulness on their additive category preserves this
property. Hence the infinite B_i-coresolution of f_i B_i is minimal.

Applying Hom_{B_i}(−,L_i) to the projective resolution leaves a single
copy of k in degree j−i. The idempotent e_j acts by zero on this
cohomology since it corresponds to the summand e_i B_i of T_{ij}.
This proves the stated formula for L_i and also exact pd T_{ij}=j−i.

## The modules of each injective dimension

Apply Hom_Σ(−,V_i) to the chain from M_p to M_i. It gives a projective
resolution of the left B_i-module Hom_Σ(M_p,V_i), since the higher
extensions from M_l to V_i vanish for l≤i. The first term is B_i f_i,
with all intermediate terms in add(B_i e_i). The maps between these
projectives are radical by full faithfulness on add(V_i) and minimality
over Σ. On dualizing, the resulting exact sequence is

    0 → Y_{p,i} → D Hom_Σ(I_p,V_i) → ⋯
      → D Hom_Σ(I_{i−1},V_i) → J_i → 0.

All terms strictly between Y_{p,i} and J_i are projective-injective
since D(B_i e_i)≅e_i B_i. To see directly that these are projective
covers from the right, the kernel at each step is indecomposable and
nonprojective as follows. For l≤i, Hom_Σ(M_l,V_i) is indecomposable
by full faithfulness of Hom_Σ(−,V_i) on finite modules, using the
injective cogenerator Σ (or the preceding generator argument after
duality). Thus Y_{l,i} is indecomposable. It cannot be projective:
the sequence starting there computes

    Ext^a_{B_i}(L_i,Y_{l,i}) = k for a=i−l,   0 otherwise,    a≥0.

Indeed only J_i in that injective resolution has a nonzero map from
L_i. Projectives have zero Ext from L_i in all degrees. A redundant
projective summand of a surjection in the displayed sequence would
split off the kernel, which we have just excluded. This proves the
syzygy formula. The same computation gives id and dominant dimension
i−l, since L_i detects the sole nonprojective injective type.

As J_i is a summand of DB_i, the regular Ext vanishing above and
dimension shift give Ext^{>0}(Y_{p,i},B_i)=0. Nonprojectivity now
forces infinite pd by the last differential test for finite projective
dimension. Shifting the first variable in the self-Ext calculation
and then the second one through the projective-injective terms yields
Ext^a(Y_{p,i},Y_{p,i})≅Ext^a(J_i,J_i)=0 for a>0.

Finally tensor the left projective resolution of Hom_Σ(M_p,V_i) with
T_{ij} over B_i. Composition identifies each resulting term with the
corresponding Hom into V_j, since the terms before tensoring came from
add(V_i). This new complex resolves Hom_Σ(M_p,V_j) by the same
vanishing for l≤j. Duality gives F_{ij}(Y_{p,i})≅Y_{p,j} as claimed.

The general [Chen–Hu–Qin–Wang transfer](2026-10-08-093847-initial-source-matches.md#symmetric-stratification-and-arc-transport)
concerns existence of ARC failures. For a singular equivalence its
adjoint tuple and preservation hypotheses still apply. The explicit
formulas here use the particular classical tilting modules.
