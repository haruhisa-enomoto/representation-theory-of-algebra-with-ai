# Ext criteria for projective reflexives, rigidity, and extension-closure

Date: 2026-09-13T17:04:07+09:00
Agent: /root
Status: proved/agent, with separately identified literature statements

## Scope and notation

The owner redirected the thread to three properties: ref A = proj A,
ref-rigidity, and extension-closure of ref A inside mod A. General Auslander
and Morita–Tachikawa correspondences are not the current research direction.
This note gives homological criteria for the three properties without using
those correspondences.

All algebras are nonzero and finite-dimensional over a field k; all modules
are finite right modules unless a left side is specified. Put

E₂(A) = {N ∈ mod A : Ext¹_A(N,A) = Ext²_A(N,A) = 0}.

For a left A-module L, write s.grade L ≥ 2 to mean that every left submodule
U ⊆ L satisfies Hom_{Aᵒᵖ}(U,A) = Ext¹_{Aᵒᵖ}(U,A) = 0. Thus this is a
condition on all submodules, not just on L itself. If
0 → {}_A A → I⁰ → I¹ → ... is a minimal injective resolution, it is
equivalent to Hom_{Aᵒᵖ}(L,I⁰ ⊕ I¹)=0. Here Hom_{Aᵒᵖ} denotes Hom of
left A-modules, viewed as right Aᵒᵖ-modules.

## The projectivity test

**Theorem.** For every finite-dimensional A,

ref A = proj A if and only if E₂(A) = proj A.

In words, vanishing of the first two Ext groups against the regular module
must detect projectivity. This exact equivalence is already stated for any
artin algebra by Ringel–Zhang, *Gorenstein-projective modules over short local
algebras*, arXiv:1912.02081v6, Section 1.4, source lines 221–236:
`references/items/arxiv/1912.02081v6/source/arxiv-source.tex`.
The surrounding paper specializes to short local algebras, but this passage
explicitly has arbitrary artin-algebra scope. We include a direct proof.

### Reflexives as second syzygies of modules in E₂(A)

If N ∈ E₂(A), take a beginning of a projective resolution

0 → X → P₁ → P₀ → N → 0.

The two Ext vanishings imply that its dual is exact:

0 → N* → P₀* → P₁* → X* → 0.

Dualizing again identifies X** with ker(P₁ → P₀)=X, compatibly with
evaluation. Hence X is reflexive.

Conversely, for X reflexive choose a projective presentation of its left
dual, Q₁ → Q₀ → X* → 0. Dualizing gives

0 → X → Q₀* → Q₁* → N → 0.

The original presentation and X ≅ X** show Ext¹_A(N,A)=Ext²_A(N,A)=0.
Thus every reflexive X occurs as a second syzygy of some N ∈ E₂(A), allowing
nonminimal projective resolutions. Dimension shifting gives

Ext¹_A(X,A) ≅ Ext³_A(N,A).

If ref A = proj A, then for N ∈ E₂(A) its second syzygy X is projective.
Writing L=ΩN, one has Ext¹_A(L,X)=0 because Ext²_A(N,A)=0 and X is
projective. Thus 0→X→P₁→L→0 splits and L is projective. Now
Ext¹_A(N,L)=0 similarly, so 0→L→P₀→N→0 splits and N is projective.
Conversely, if E₂(A)=proj A, the displayed realization of any reflexive X
as a second syzygy of a projective N shows X is projective by splitting.

The condition is left-right symmetric: algebra duality identifies ref A
with the opposite of ref Aᵒᵖ and carries projectives to projectives. No
claim is made that testing only simple modules suffices.

## An exact extension-closure criterion

**Theorem.** The following conditions are equivalent:

1. ref A is extension-closed in mod A.
2. For every reflexive right module Y,
   s.grade_{Aᵒᵖ} Ext¹_A(Y,A) ≥ 2.
3. For every N ∈ E₂(A),
   s.grade_{Aᵒᵖ} Ext³_A(N,A) ≥ 2.
4. For every N ∈ E₂(A),
   Tor³_A(N,I⁰ ⊕ I¹)=0,
   with I⁰,I¹ from the left regular injective resolution above.

Condition 3 makes no reference to reflexive modules or to middle terms of
extensions. It is still a test over all N with the two initial Ext
vanishings; a finite quiver test is not asserted.

### The defect of one extension

Consider 0→X→E→Y→0 with X,Y reflexive. Set

K = im(E*→X*),
C = coker(E*→X*) = im(X*→Ext¹_A(Y,A)).

Thus C is a left submodule of Ext¹_A(Y,A). Dualizing
0→K→X*→C→0 gives

0→C*→X→K*→Ext¹_{Aᵒᵖ}(C,A)→Ext¹_{Aᵒᵖ}(X*,A).

Dualizing 0→Y*→E*→K→0 initially gives 0→K*→E**→Y. The last map is
surjective: its composite with E→E** is the original surjection E→Y,
under Y≅Y**. Compare the short exact rows

0→X →E  →Y→0,
0→K*→E**→Y→0.

The snake lemma therefore identifies

ker(E→E**) ≅ C*,
coker(E→E**) ≅ ker(Ext¹_{Aᵒᵖ}(C,A)→Ext¹_{Aᵒᵖ}(X*,A)).

Consequently condition 2 implies E is reflexive, proving 2⇒1.

For the converse, fix Y reflexive and any left submodule
C⊆Ext¹_A(Y,A). Choose generators c₁,...,c_m of C. The extension class
(c₁,...,c_m) ∈ Ext¹_A(Y,A^m) gives 0→A^m→E→Y→0 whose dual connecting
map (A^m)*→Ext¹_A(Y,A) has image exactly C. If ref A is extension-closed,
E is reflexive. In the defect calculation X=A^m, so Ext¹_{Aᵒᵖ}(X*,A)=0.
It follows that C*=0=Ext¹_{Aᵒᵖ}(C,A). This proves 1⇒2 for every C.

The second-syzygy realization above and dimension shifting prove 2⇔3.
For any injective left module I there is a natural isomorphism

Hom_{Aᵒᵖ}(Ext³_A(N,A),I) ≅ Tor³_A(N,I),

obtained from a finite-projective resolution and exactness of Hom(−,I).
The characterization of strong grade via I⁰,I¹ now proves 3⇔4.

This direct proof is recorded as proved/agent. It is closely related to
Hoshino's extension-defect arguments and work on extension-closure of
torsionfree modules, but no exact literature attribution for these four
equivalent conditions is asserted.

## Weaker sufficient hypotheses than the two-sided (2,2)-condition

The criterion immediately proves extension-closure of ref A in either case:

- id(A_A) ≤ 2: Ext³_A(N,A)=0 for all N.
- pd({}_A I⁰), pd({}_A I¹) ≤ 2: Tor³_A(N,I⁰⊕I¹)=0 for all N.

The second is the (3,2)-condition on the left regular injective resolution,
using the convention pd I^i < l for i<n in an (l,n)-condition. It is
one-sided; the conclusion here concerns reflexive right modules. These
sufficient conditions are Hoshino, *Extension closed reflexive modules*,
Arch. Math. 54 (1990), 18–24, Proposition 1.6, p.19, with sides exchanged
from his left-module convention. They were visually checked against PDF
page 2 of the Benson original, rather than inferred from OCR inequalities.

The proof of sufficiency alone is not a necessity theorem for the
(3,2)-condition. For example, whenever ref A=proj A, extension-closure
holds automatically, irrespective of other injective-resolution bounds.

The familiar stronger hypotheses remain useful: under the two-sided
(2,2)-condition one has ref A=Ω²(mod A), and hence

ref A=proj A if and only if gl.dim A≤2.

Hanihara's quasi-abelian characterization concerns the two-sided (2,2)
condition; it must not be identified with ambient extension-closure.

## The extra requirement for ref-rigidity

For basic A, combine the projectivity test with the previously proved exact
corner criterion. A is ref-rigid if and only if:

1. E₂(A)=proj A;
2. no nonempty proper vertex sum e satisfies both
   Ae∈ref(eAe) and A≅End_{eAe}(Ae) via the left-action map.

Once condition 1 is known, condition 2 is a finite list of explicit
double-dual and endomorphism-map tests. This quantifies over corners of A,
not over all comparison algebras. We do not currently have a simpler
criterion eliminating these corner interactions for arbitrary A.

The resulting implication chain is

ref-rigid ⇒ ref A=proj A ⇒ ref A extension-closed in mod A.

Both implications are strict. The Auslander algebra of the dual numbers
has ref=proj but is not rigid; the dual numbers have ref=mod, so are
extension-closed, but possess a nonprojective reflexive simple. These are
the already proved examples in reflexive-categories:4.

## Ambient extension-closure is not invariant under reflexive equivalence

Ringel's *Simple reflexive modules over finite-dimensional algebras*,
arXiv:2004.12208v1, Section 2.1, constructs an eight-dimensional algebra H
over an algebraically closed field whose two simple left modules are both
reflexive and whose only nonprojective indecomposable reflexive left modules
are those simples. Its two indecomposable projectives have dimensions three
and five; H is not self-injective. The exact source is
`references/items/arxiv/2004.12208v1/source/arxiv-source.tex`, lines 144–181
(presentation and basis), 213–269 (torsionless modules, approximation
calculation, and reflexive classification).

Take A=Hᵒᵖ to use right modules. Then ref A is not extension-closed:
otherwise, containing every simple, it would contain every finite module
by induction on composition length. This contradicts the displayed
classification (in particular the nonprojective nonsimple torsionless
modules B,C of Ringel's notation are not reflexive).

However ref A has a finite additive generator T consisting of the two
projectives and two simples. By reflexive-categories:1, for C=End_A(T),

ref C = proj C ≃ₖ ref A.

The category ref C is extension-closed in mod C because extensions with
projective quotient split. Thus extension-closure depends on the ambient
embedding, and is not an invariant of the abstract k-linear ref category.
This consequence is proved/agent from Ringel's exact example and our
enlargement lemma; it does not assert an exact equivalence for the ambient
module exact structures.

## Literature checks and limits

- Ringel–Zhang, arXiv:1912.02081v6, lines 221–236: the projectivity test has
  arbitrary artin scope, despite the paper's local specialization.
- Hoshino, Proposition 1.6, p.19: the sufficient injective-resolution and
  self-injective-dimension bounds above, checked against the source image.
- Hoshino, Theorem 2.3, p.21: a different exact result characterizes the
  conjunction of extension-closure of torsionless modules and of reflexive
  modules. It must not be quoted as an iff for reflexives alone. This scope
  distinction was checked against PDF page 4.
- Hanihara, arXiv:2412.19625v1, source lines 149–160 and 357–364: conventions
  for (l,n) and the grade criterion identifying Ω² with ref.

The Hoshino original is
`[local literature archive: hi/hoshino/extension-closed-reflexive-modules.pdf]`.
Reusable text is `references/derived/text/hoshino-extension-closed-reflexive-modules.txt`;
the visually checked pages are under
`references/derived/pages/hoshino-extension-closed-reflexive-modules/`.
Public sources:
https://arxiv.org/abs/1912.02081v6,
https://doi.org/10.1007/BF01190663,
https://arxiv.org/abs/2004.12208v1,
https://arxiv.org/abs/2412.19625v1.

These are homological characterizations and reductions, not a claimed
classification by quivers and relations or a finite algorithm for arbitrary A.

## Canonical implications

E₂(A) gives a common homological formulation of projective reflexives and
extension-closure. Ref-rigidity adds finite proper-corner exclusions to
the former. The three properties form a strict implication chain, and
ambient extension-closure is not preserved by abstract reflexive equivalence.
Hoshino's (3,2) sufficiency is broader than the (2,2) sufficient condition
previously emphasized in the discussion.
