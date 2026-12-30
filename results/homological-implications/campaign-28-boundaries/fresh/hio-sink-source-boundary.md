# HIO regular sink/source conjecture: current constructing boundary

Constructing author: `/root/fresh_candidates`, 2026-09-28.
No full resolution is claimed. No independent audit or computation was
performed. The elementary obstruction below is proved/agent.

## Exact existing target and status

The pre-existing ninth-campaign formal inventory, zero-based entry 174,
records arXiv:1205.1272v1, source `arxiv-source.tex:1281--1283`:
for n≥2 no indecomposable n-regular module has a sink or source morphism
in C⁰. The ambient algebra Λ is n-representation-infinite over a field.

The source defines T=ν[-n], where ν is the derived Serre functor, and

    R = {X in mod Λ : T^j X lies in mod Λ for every integer j}.

Its trichotomy gives C⁰=P∨R∨I, with P and I the higher preprojective and
preinjective subcategories. The target concerns ordinary right/left almost
split morphisms in C⁰, not n-almost split sequences.

Targeted searches of current ledgers, claims, settled indexes and active
records found no closure or separate allocation of this exact assertion.
The PCR August 22 HIO release concerns Conjecture 6.9 asserting R≠0 and is
distinct. Root owns the current-version and forward-source screen; no
external current-status conclusion is claimed here.

## Previously supplied constructing ingredient

The prior author `/root/homological_candidates` isolated an extension
realization criterion at

    ../../2026-09-28-twenty-sixth/homological/
    hio-extension-realization-criterion.md.

Its conditional theorem proves the desired conclusion if
Ext_R^j(U,V)→Ext_Λ^j(U,V) is surjective for j=n−1 and n. I used that
statement by provenance and did not recheck its proof. The same author
explains why ordinary extension closure supplies only degree one.

HIO itself proves immediately after the target (source 1287--1305) that
a hypothetical sink/source yields an ordinary almost split short exact
sequence entirely in R. Repeating that reduction does not constitute a
new attack. Likewise the later R=qgr₀Π description has the extra graded
coherence hypothesis on Π and cannot silently supply the full-scope
extension-realization theorem.

## An exact obstruction to the injective-envelope route

Let 0≠X∈R and n≥2. For any exact sequence

    0 → X → J → Z → 0

with J an injective Λ-module, its cokernel Z does **not** lie in C⁰.

Indeed, applying Hom_Λ(DΛ,−) and using injectivity of J gives

    Ext_Λ^(n−1)(DΛ,Z) ≅ Ext_Λ^n(DΛ,X).

Serre duality gives

    D Ext_Λ^n(DΛ,X) ≅ Hom_Λ(X,T(DΛ))
                     ≅ Hom_Λ(T^(-1)X,DΛ).

The last space is nonzero: T^(-1)X is a nonzero module by regularity,
and DΛ is an injective cogenerator. On the other hand DΛ belongs to I,
and C⁰ is characterized by the vanishing of
Ext_Λ^i(P∨I,−) for 1≤i≤n−1. Thus Z∉C⁰.

Dually, the kernel of any projective epimorphism onto a nonzero regular
module fails to belong to C⁰. The argument is the dual one; the displayed
injective version alone suffices to identify the failed route.

Consequently ordinary injective or projective dimension shifting cannot
realize the required higher extensions inside C⁰, let alone inside R.
This is an obstruction to that construction, not a counterexample to the
conjecture and not a proof that higher realization itself is impossible.

## Remaining gap and handoff

I tried to use actual sink/source universality in the larger category C⁰,
rather than almost-split universality merely in R, to force local higher
extension effacement. No such implication was obtained. The conjecture
remains open in this strand. A materially new next step would be a local
realization theorem around a hypothetical almost split sequence, or an
explicit regular subcategory violating the proposed conclusion; neither
has been constructed here. No canonical files, data outputs or manuscript
files were changed.
