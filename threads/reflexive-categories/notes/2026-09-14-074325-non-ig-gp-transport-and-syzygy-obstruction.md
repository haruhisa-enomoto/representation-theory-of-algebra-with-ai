# Non-IG GP transport and the third-syzygy support obstruction

Date: 2026-09-14T07:43:25+09:00
Agent: /root
Status: proved/agent; identified Kong–Zhang inputs proved/literature

## Checked input without an IG hypothesis

Fan Kong and Pu Zhang, *From CM-finite to CM-free*, Journal of Pure
and Applied Algebra 220 (2016), 782–801,
[arXiv:1212.6184v2](https://arxiv.org/abs/1212.6184v2).
Checked source: `references/items/arxiv/1212.6184v2/source/newCMfinite.tex`.
Lines 797–818 define G(M) using exact bi-infinite complexes in add M
which remain exact under Hom(M,−) and Hom(−,M), and prove G(M)⊆GP A
for a GP generator M. Lines 888–898, theorem `exp`, give
G(M)≃GP End_A(M). Lines 966–1007, theorem `free`, show that the
relative Auslander algebra of every GP-finite algebra is CM-free.
The source uses left modules and the opposite endomorphism ring;
applying it to Aᵒᵖ gives our right-module convention with End_A(M).
None of these statements assumes that A is Iwanaga-Gorenstein.

## A generator-change theorem for arbitrary finite-dimensional algebras

Let M∈GP A, A∈add M, Γ=End_A(M), H=Hom_A(M,−), and let F be
the inherited exact structure on GP A. Then the following are equivalent:

1. H induces a k-linear equivalence GP A≃GP Γ.
2. GP A has a Frobenius exact structure F'⊆F whose projective-injectives
   are precisely add M.

For 2⇒1, every X∈GP A has a complete resolution by add M in F'.
This is an exact A-module complex because F'⊆F, and both Hom(M,−)
and Hom(−,M) preserve its exactness because M is projective-injective
in F'. Hence GP A⊆G(M). Kong–Zhang gives the reverse inclusion
and G(M)≃GP Γ, proving the conclusion.

For 1⇒2, pull back the inherited Frobenius exact structure of GP Γ.
The projective-injectives pull back to add M. Every resulting conflation
is exact over A: apply the exact functor Hom_Γ(H(A),−), since H(A)
is projective, and identify its values on H(X) with Hom_A(A,X)≅X.
Thus the pulled-back structure is contained in F. This also handles
A∈add M without requiring a particular copy of A to split off M.

This is a criterion using exact structures on the original additive
category, with the finite-type implementation below. It does not
assert a canonical minimum for arbitrary GP A.

## Finite GP type: a maximum and actual cycle operations

Suppose E=GP A=add G and Δ=End_A(G), with A not necessarily IG.
Kong–Zhang proves GP Δ=proj Δ≃E. Thus Δ is a canonical largest
basic algebra representative of the additive GP-equivalence class.
Indeed, for any GP B≃E, the image of a basic regular B is a sum of
distinct indecomposables of E. Its endomorphism ring is a corner of
Δ. The largest choice, all indecomposables, is Δ itself.

Enomoto's finite-type classification of exact structures on proj Δ
does not require finite global dimension. Checked source:
[arXiv:1705.02163v4](https://arxiv.org/abs/1705.02163v4), local
`arxiv-source.tex` lines 1020–1031, 1102–1126, and 1235–1263.
Frobenius structures correspond to unions of cycles of
S↦D Ext²_Δ(S,Δ) on 2-regular simples; enough projectives and
injectives hold automatically over the artinian base.

Let T be the cycle union for the inherited exact structure F of GP A.
Every union T'⊆T gives a smaller Frobenius structure F'. Its
projective-injective generator M_{T'} contains A additively, so the
preceding theorem proves

    GP End_A(M_{T'}) ≃ GP A.

In Δ coordinates these are e_{T'}Δe_{T'}, retaining the vertices
outside T'. The empty union gives Δ and the original T gives A.
Thus these are genuine homologically specified GP-preserving operations
without the IG hypothesis.

What is not proved here is that increasing T beyond the inherited
union, in particular selecting all available cycles, still gives a
full GP realization. Exact-structure classification supplies a Frobenius
category and its projective generator, but claim 47's finite-global-
dimension argument no longer supplies density in the entire GP category
of its endomorphism algebra. CM-freeness of Δ supplies the maximum;
it has not here been proved to settle this density problem for larger
cycle unions. No counterexample to that possible extension is claimed.

## Ordinary third syzygies: the next support cutoff fails

Use the symbolic algebra from the
[degree-truncation note](2026-09-13-181451-degree-truncations-and-cover-minima.md#degree-2-does-not-give-3-torsionfree-equivalence):

    Λ=k(1 --a→ 2 --b→ 3 --c→ 1)/(ab,ca),
    e=e₁+e₂,       B=eΛe.

Paths concatenate left to right. The omitted right and left simples
have Ext into Λ vanishing in degrees 0,1,2; therefore the two-sided
I⁰,I¹,I² support cut is B. This B is the self-injective radical-square-
zero two-cycle, with four indecomposable modules.

The projectives have series Q₁=[S₁/S₂], Q₂=[S₂/S₃/S₁], and
Q₃=[S₃/S₁]. Since rad Q₂≅Q₃, pd S₂=1. Then rad Q₁=S₂ gives
pd S₁=2, and rad Q₃=S₁ gives pd S₃=3. Hence gl.dim Λ=3 and

    Ω³(mod Λ)=proj Λ   (three indecomposables),
    Ω³(mod B)=mod B    (four indecomposables).

These are not additively equivalent. This disproves the proposed
degree-0,1,2 support rule for ordinary third syzygies, not merely for
3-torsionfree modules. Projectives are included in these syzygy
categories. The example does not exclude every possible finite
homological reconstruction criterion, and no general syzygy minimum
theorem is established here.

## Canonical implications

The non-IG GP setting has a general Frobenius-structure transport
criterion, a canonical CM-free maximum in finite GP type, and explicit
cycle operations below the inherited Frobenius structure. Extending
the maximum-cycle minimum theorem remains a density question here.
For ordinary Ω³, the next injective-support cutoff is refuted.
