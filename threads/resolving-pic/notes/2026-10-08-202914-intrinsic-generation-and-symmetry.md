# Intrinsic extension generation, dimension symmetry and the Frobenius consequence

Date: 2026-10-08T20:29:14+09:00
Agent: /root

The owner requested further implications toward a possible paper proposing
natural replacements for refuted homological conjectures. This note develops
the existing thread; it does not initiate manuscript editing or a full-resolution
campaign. Results are proved/agent, not independently audited or owner-checked.
The candidate conjectures remain open here. No novelty claim is made.

## Fixed setting

Fix a field k. Exact categories E are skeletally small, Hom-finite, k-linear
and idempotent-complete. P denotes an exact projective generator. When E is
dualizing it has a finite injective cogenerator I by resolving-pic:2 and 8.
All generator and cogenerator assertions use deflations and inflations.
Set B=End_E(P)^op; F=Hom_E(P,-) is the exact Morita embedding into mod B.
Finite modules are left modules. Counts ignore summand multiplicities.

## A stronger intrinsic characterization

Say E has **uniform finite extension generation** if there exist G in E and
an integer r≥1 such that every object of E is a direct summand of an object
with an admissible filtration of length at most r whose factors belong to
add G. Equivalently E=add F_r(add G), where filtrations and conflations are
taken inside E. This definition permits no shifts or syzygies for free.

**Theorem.** The following are equivalent:

1. E is a dualizing k-variety.
2. F(E) is contravariantly finite in mod B.
3. F(E) is functorially finite in mod B.
4. E has uniform finite extension generation.

If B is nonzero, one may take r to be the Loewy length of B. Applying
the dual argument using I also gives a bound by the Loewy length of End_E(I).

**Proof.** The first three equivalences are resolving-pic:8. For (2) ⇒ (4),
let X=F(E), and choose minimal right X-approximations X_j → S_j of the
finitely many simple B-modules. The approximation horseshoe of
Auslander–Reiten, applied to the semisimple radical layers, gives
X=add F_r(add M), where M is the direct sum of the X_j and rad(B)^r=0.
This is the argument recalled by Chen in his proof of the Krause–Solberg
corollary; the indexing slip in the displayed bound is already discussed in
the first thread note. Transport the filtrations through the exact equivalence.

For (4) ⇒ (3), the Morita image is full, extension-closed and summand-closed,
so F(E)=add F_r(add F(G)), with the extensions now taken in mod B. Chen's
finite-extension corollary implies this is functorially finite. Finally E^op
is dualizing with projective generator I, giving the dual Loewy bound. QED.

One may describe r−1, minimized over G, as an intrinsic extension dimension,
but the explicit definition is essential. It is not the ambient extension
dimension of a subcategory used, for example, by Zheng–Tian–Shu: that
definition allows G anywhere in mod B and only requires containment in its
extension closure. The ambient quantity is finite for every subcategory
because mod B itself has a radical-filtration bound. Our G must belong to E,
and the exact closure must equal E.

**Corollary.** If X⊆mod A and Y⊆mod B are resolving and exact equivalent,
then X is contravariantly finite if and only if Y is. The same holds for
functorial finiteness. This is independent of the chosen resolving realization.

This follows by transporting the underlying dualizing property, or by
transporting the bounded filtrations and applying the theorem. It does not
assert preservation under arbitrary exact embeddings without resolving images.

There is also a finite family of functor tests. For simple B-modules S_j,
put H_j=Hom_B(F(-),S_j). Then E is dualizing if and only if all H_j are
finitely generated: these are exactly right X-approximations of simples,
and Auslander–Reiten's criterion upgrades them to approximations of all
modules. Each D H_j is already finitely presented, using a projective
presentation of DS_j and the representables E(P,-). Thus failure of
dualizingness in this setting is witnessed by the dual of one of this finite
list of finitely presented functors failing even to be finitely generated.

## Two central conjectures and a common weaker assertion

These are working formulations over the fixed field, not claims of new
terminology or published priority. All E below are dualizing exact categories
in the fixed setting.

- **Dualizing counting:** |P|=|I|. This is resolving PIC.
- **Dualizing dimension symmetry:** pd_E I is finite if and only if
  id_E P is finite.
- **Dualizing Frobenius assertion:** if Proj(E) and Inj(E) are comparable
  by inclusion, then E is Frobenius.

They can all be reformulated with uniform finite extension generation in
place of dualizingness. Merely changing the name of a formulation does not
create another conjecture node.

## Dimension symmetry is good Wakamatsu tilting

**Theorem.** Universally over finite-dimensional k-algebras, dualizing
dimension symmetry is equivalent to:

> Every good Wakamatsu tilting module of finite projective dimension is tilting.

It implies ordinary Gorenstein symmetry over k. If both pd_E I and id_E P
are finite, the equality |P|=|I| already holds without a conjecture.

**Proof.** Given E, the image T=F(I) is the good Wakamatsu module generating
the core of the complete hereditary cotorsion pair attached to F(E).
Since F(E) is resolving, pd_E I=pd_B T. For finite projective dimensions
this also follows by taking ambient projective resolutions, whose syzygies
stay in F(E), and transporting back.

Suppose the good Wakamatsu assertion holds and pd_E I is finite. T is
tilting, so B admits a finite add T-coresolution. Its successive kernels
belong to F(E), working backwards from the last term since F(E) is
resolving. Thus it transports to a finite add I-coresolution of P, and
id_E P is finite. Applying the same argument to E^op proves the reverse
direction; E^op is again dualizing and exchanges P and I.

Conversely, realize a good T as the core of a complete hereditary pair
(C,V) in mod A. E=C is dualizing with P=A and I=T. If pd_A T is finite,
dimension symmetry gives id_C A finite. Enough injectives then yields a
finite add T-coresolution of A. Together with self-orthogonality and finite
projective dimension this is precisely the classical tilting condition.

For E=mod A, P=A and I=DA. The symmetry assertion becomes
id(A_A)<infinity if and only if id(_A A)<infinity, the usual Gorenstein
symmetry conjecture. Finally, if both relative dimensions are already finite,
the Morita image T is tilting without using a conjecture. The classical
summand count for tilting modules gives |I|=|T|=s(B)=|P|. QED.

The unrestricted exact-category WTC/dimension-symmetry equivalence is already
in Enomoto's 2023 paper, lemma `wtc-gsc`. The present assertion restricts
that mechanism to dualizing categories, with the good-module identification
supplied by this thread. No implication between the full dualizing counting
and dimension-symmetry statements is established. Dimension symmetry does
imply counting in the subcase where either of the two dimensions is finite.

## The common Frobenius consequence and its module equivalents

**Theorem.** Both dualizing counting and dualizing dimension symmetry imply
the dualizing Frobenius assertion. Universally, the latter is equivalent to
each of the following:

1. Every good Wakamatsu tilting generator is projective.
2. Every good Wakamatsu tilting projective module is a generator.

Thus it has both a generator form of ARC and a projective-dimension-zero
form of good Wakamatsu tilting. These are equivalent nodes, not additional
independent conjectures.

**Proof of the implications.** Counting makes comparable finite sets of
indecomposable projectives and injectives equal. For dimension symmetry,
suppose Inj(E)⊆Proj(E). Then pd_E I=0, so id_E P is finite. Take a finite
injective coresolution of P. All its terms are projective, so splitting
backwards from its last term shows P is injective. Hence the classes coincide.
The other inclusion follows by passage to E^op.

**Proof of the equivalences.** If T is a good generator, realize it as the
injective cogenerator of a dualizing resolving category C with projectives
add A. Since add A⊆add T, Frobenius gives add T=add A. If T is good and
projective, the reverse inclusion gives the same conclusion.

Conversely, suppose assertion (1) holds universally. For any E with
Proj(E)⊆Inj(E), its Morita image T of I is a good generator over B, and
is therefore projective. This makes E Frobenius. Applying this argument to
E^op handles the other inclusion. Assertion (2) works the same way, starting
with Inj(E)⊆Proj(E). QED.

Both equivalences change algebras as necessary; no unsupported fixed-algebra
identification of the two module statements is claimed.

## Consequences already follow from the Frobenius assertion

The previous ARC/Tachikawa and weak Gorenstein consequences need only this
common weaker conjecture, rather than all of resolving PIC.

For Ext_A^{>0}(M,M⊕A)=0 and X=res M contravariantly finite, one has
X⊆^perp A and M in Inj(X), because X⊆^perp M. Thus every projective
of X is injective; the Frobenius assertion forces M to be projective.
Alternatively use X=^perp(A⊕M) when that category is contravariantly finite.
On self-injective algebras this specializes to the Tachikawa II restriction.

For X=^perp A contravariantly finite, all ambient projectives are again
relatively injective. Frobenius gives ^perp A=Gproj A by the complete
resolution construction in the previous note, and hence the left Nunke
assertion. This does not force finite self-injective dimension.

For a nonprojective ARC witness M, the Frobenius assertion would therefore
force res M and ^perp(A⊕M) to be nondualizing and to fail uniform finite
extension generation. This is a concrete structural prediction about the
known witnesses, conditional on the candidate conjecture.

## What cannot be repaired by ambient dualizingness

Every finite module category mod A is dualizing and has uniform finite
extension generation. Thus unrestricted self-orthogonal boundedness, ARC,
or finitistic dimension for all dualizing exact categories still includes
the refuted module-category assertions. Likewise, being Gorenstein-projective
or working over a symmetric algebra does not repair ARC/Tachikawa, by the
audited witnesses in openai-homological-counterexample-audit:1–2.

For the restricted ARC/boundedness branch, dualizingness must be imposed on
the module's associated resolving or perpendicular category. This distinction
prevents the conjecture map from merely repackaging known false statements.
In contrast, dimension symmetry on mod A is the surviving Gorenstein
symmetry question, so that specialization supplies a substantial benchmark.

## Literature checks and presentation boundary

The extension-generation proof uses Chen, arXiv:0809.3387v2, TeX
`references/items/arxiv/0809.3387v2/source/arxiv-source.tex`, lines 445–479
and 561–579, crediting Gentle–Todorov, Sikko–Smalø and Auslander–Reiten.
The dualizing and Morita inputs are source-matched in the preceding note.
Enomoto, arXiv:2301.13498v2, TeX lines 930–959, supplies the unrestricted
exact WTC/dimension-symmetry precedent and proof method. Wei's good-module
theory and Chen–Wei's counter-equivalences remain the earlier inputs.

For the terminology distinction, Zheng–Tian–Shu, arXiv:2405.02921v2,
`source/21.extension-dimension-and-global-dimension.tex`, lines 345–365,
explicitly allows the extension generator outside the subcategory. We do
not use that ambient invariant as a replacement for our intrinsic condition.

Forward citations of Enomoto's classifying-exact-categories paper were
queried through both providers with completed pagination: 27 deduplicated
records. Titles were screened. The recent *The resolving completion of an
exact category*, arXiv:2603.13022v1, was inspected at its dualizing/tilting
discussion, TeX lines 790–832; that discussion concerns finite tilting
resolving completions and does not supply the general characterization
above. This was focused inspection, not full-paper audit.

Wei's published DOI 10.1017/nmj.2019.35 returned two deduplicated citing
records with completed provider pagination: *Cochain complexes over an
endofunctor* and journal back matter. The graph is sparse and does not
certify absence of further literature. These searches are source-discovery
checks, not a completed citation/priority audit for a manuscript. Classical
inputs and the existing exact WTC lemma must receive explicit credit.

The potential paper's contribution would be a common intrinsic finiteness
condition, its module and exact-category dictionaries, and the resulting
restricted conjecture graph. The word "major" is a motivation, not a proved
assessment of novelty or depth of every resulting question.

## Canonical implications

Strengthen the intrinsic realization claim by uniform finite extension
generation and add the good-WTC/dimension-symmetry equivalence and the
common Frobenius module equivalences. Keep conjectures open. Record a compact
research framework for possible later manuscript development, without writing
or modifying a manuscript.
