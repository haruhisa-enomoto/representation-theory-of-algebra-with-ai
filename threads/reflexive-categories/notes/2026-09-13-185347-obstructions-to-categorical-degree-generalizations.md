# Obstructions to categorical degree generalizations

Date: 2026-09-13T18:53:47+09:00
Agent: /root
Status: proved/agent for the obstruction theorems; literature scope specified below

## Target and outcome

The owner authorized proceeding with the clarified question: find naturally
attached categories C_r(A) such that equivalence of these categories has
minimal algebras characterized by K_r(A)=all vertices. Here K_r detects
Ext in degrees 0 through r of the corresponding right or left simple into
the regular module. The degree-one answer is ref A. A relation defined by
the degree-tested corner operations does not answer this question.

This investigation establishes two obstructions to natural candidates. The
first rules out every full module subcategory between projectives and
torsionless modules for degree zero. The second rules out remembering all
ambient short exact sequences in ref as the degree-two interpretation.
Neither obstruction rules out all possible naturally attached categories.
The requested positive interpretation remains unresolved.

## Degree zero: a whole class of module subcategories cannot work

**Theorem.** Suppose an assignment A↦C(A), for finite-dimensional algebras,
gives a full k-linear subcategory satisfying

proj A ⊆ C(A) ⊆ torsionless A.

For every finite acyclic quiver Q, if C(B)≃C(kQ), then B is Morita
equivalent to kQ. In particular every kQ is minimal for this equivalence.
The assignment need not be additive away from hereditary algebras.

**Proof.** Let H=kQ. Every submodule of a projective H-module is projective,
so C(H)=proj H. Pull the regular B-module back under the equivalence to
a projective H-module P. Full faithfulness gives B≅End_H(P).

Writing P as a direct sum of indecomposable projectives, with repetitions,
shows that B is Morita equivalent to eHe for a vertex subset e. As proved
in the [path-algebra note](2026-09-13-163155-path-algebra-rigidity.md#corners-of-a-path-algebra),
eHe is the path algebra whose arrows are paths between retained vertices
with no retained internal vertex. It is hereditary. Hence B is hereditary,
and the hypotheses imply C(B)=proj B.

If H has n simples and e retains m vertices, proj H has n indecomposables
and proj B has m. Equivalence forces m=n, so P is a projective generator
and B is Morita equivalent to H. This proof does not use any of the new
minimum theorems. ∎

For H=k(1→2→3), soc H_H contains only S₃, while the left socle
contains only L₁. Thus K_0(H)={1,3}. H is nevertheless minimal for
every category assignment covered by the theorem. Consequently K_0(A)=all
vertices is not even a necessary condition for these categorical minima.

This applies to torsionless modules, syzygy subcategories containing
projectives, reflexive modules, higher torsionfree modules, and Gorenstein
projectives when used as full k-linear module categories. It is a direct
obstruction to the minimum characterization, not merely failure of one
prescribed corner functor to be an equivalence.

## Remembering ambient short exact sequences can recover the algebra

The next lemma concerns arbitrary full additive module subcategories.
No exact-structure axioms are needed: the data remembered are simply which
three-term diagrams are short exact in the ambient module category.

**Lemma.** Let E_A⊆mod A and E_B⊆mod B be full additive subcategories
containing all projectives. Suppose E_A has all categorical kernels. If
a k-linear equivalence E_A≃E_B preserves and reflects the ambient short
exact sequences, then A and B are Morita equivalent.

**Proof.** E_B also has categorical kernels. A categorical kernel
u:K→X of f:X→Y in E_A is its actual module kernel. Indeed, applying
Hom_A(A,−) to its universal property gives exactness

0→Hom_A(A,K)→Hom_A(A,X)→Hom_A(A,Y),

which is exactly 0→K→X→Y on underlying vectors and module maps.

For X∈E_A, choose a finite projective surjection P→X. Its kernel
therefore lies in E_A, so 0→K→P→X→0 is among the remembered diagrams.
An object Q is projective with respect to all these diagrams iff Q is
an ordinary projective A-module: the forward implication splits the
just-constructed surjection P→Q, and the reverse is usual projectivity.
Thus proj A is intrinsically recoverable from this diagram data. The
same holds for B, so the equivalence restricts to proj A≃proj B.
This is Morita equivalence. ∎

Consequently, when ref A has categorical kernels, its ambient short exact
sequence data makes it Morita-rigid. This includes any quasi-abelian ref A.
If ref A is extension-closed, the data are precisely its inherited exact
structure. The lemma still applies to the diagram data if extension-closure
is absent; no claim of an exact category is then needed.

This also rules out stronger enhancements that retain all this diagram
data, such as remembering both the right and the dual left ambient exact
sequences. It does not rule out every enrichment by homological data.

## A degree-two counterexample to the ambient-exactness candidate

Use the seven-dimensional algebra A with arrows

1 --a→ 2 --b→ 3 --c→ 1,    ab=ca=0,

with products concatenated left to right. The
[degree-truncation note](2026-09-13-181451-degree-truncations-and-cover-minima.md#degree-2-does-not-give-3-torsionfree-equivalence)
contains a complete symbolic proof that K_2(A)={1,2}. In particular

Ext^j_A(S₃,A)=Ext^j_{Aᵒᵖ}(L₃,A)=0 for j=0,1,2.

For e=e₁+e₂, B=eAe is the self-injective radical-square-zero two-cycle.
The established corner equivalence gives ref A≃ref B=mod B. Thus
ref A is intrinsically abelian and has categorical kernels.

For completeness, ref A is also extension-closed here. The inverse corner
equivalence is R=Hom_B(Ae,−), and since every B-module is reflexive,
its whole image is ref A. The image of R is the subcategory of T-closed
modules, where T={Y:Ye=0}; it is described by Hom_A(T,X)=Ext¹_A(T,X)=0.
The long exact sequence in the second variable shows that this subcategory
is extension-closed. This uses the earlier localization lemma.

By the preceding lemma, any algebra whose reflexive category is equivalent
to ref A with its ambient exact structure must be Morita equivalent to A.
A is therefore minimal for this natural categorical equivalence, despite
K_2(A) omitting vertex 3. The degree-two detection condition is not
necessary for minimality under ambient-exact reflexive equivalence.

Notice the complementary obstructions:

- Higher torsionfree categories identify the dual numbers and their
  Auslander algebra, making an algebra with full K_2 nonminimal.
- Ambient-exact ref equivalence makes the present A minimal even though
  K_2 is not full.

The first was established in the
[previous correction note](2026-09-13-183714-categorical-minimality-question-correction.md).
Both address categorical minima directly.

## Intrinsic enhancements and familiar stable or derived replacements

Any construction depending only on the abstract k-linear category ref A
must assign equivalent outputs to reflexively equivalent algebras. Hence
it cannot solve the degree-two minimum problem: for R=k[ε]/(ε²) and
C=End_R(R⊕k), ref R≃ref C, K_2(C) is full, but R has fewer simples.
This excludes, for example, retaining ref together with its intrinsic
maximum exact structure. A weaker invariant could identify still more
algebras; the same pair would still contradict sufficiency of full K_2.

Any invariant whose equivalences preserve the number of simples makes
every algebra minimal by that numerical criterion. Thus such an invariant
cannot yield the desired class either: H above fails full K_0, and A above
fails full K_2. This observation applies to triangulated equivalence of
bounded derived module categories, whose Grothendieck-group rank is the
number of simples.

Conversely, an invariant that assigns the same category to all nonzero
semisimple algebras cannot have the proposed minima: k×k satisfies full
K_r for every r but would share its class with k. This excludes ordinary
stable module categories and singularity categories. These are elementary
obstructions, not a classification of every conceivable invariant.

## Isbell conjugacy explains the existing reflexive category

Checked source: Tom Avery and Tom Leinster, *Isbell conjugacy and the
reflexive completion*, Theory and Applications of Categories 36 (2021),
306–347, arXiv:2102.08290v2.

- `references/items/arxiv/2102.08290v2/source/icrc6_bis.tex`, lines
  290–375: conjugacy for categories enriched in a complete, cocomplete,
  symmetric monoidal closed category.
- Same file, lines 954–1016: reflexive completion as the fixed part of
  the conjugacy adjunction, with unit X→X∨∨ an isomorphism.
- Public source: https://arxiv.org/abs/2102.08290v2.

Here is the finite-dimensional algebra specialization, checked directly.
Let P be a small skeleton of proj A and use Vect_k enrichment. A finite
module X gives the presheaf h_X=Hom_A(−,X)|_P. Its Isbell conjugate is

h_X∨(P)=Nat(h_X,h_P)=Hom_A(X,P).

Evaluation at the regular module A identifies this covariant functor with
X*=Hom_A(X,A) as a left module. Conjugating again gives the presheaf
associated to X**. The unit agrees with module evaluation. Therefore ref A
is exactly the finite-dimensional part of this enriched reflexive
completion. The functor/presheaf identifications use that all projectives
are summands of finite sums of A.

The source supplies the enriched construction and its definition; the
finite-dimensional specialization above is the direct argument. One must
not silently apply all later theorems of the source in enriched form:
at lines 1423–1428 the authors explicitly restrict the later density
discussion to unenriched categories.

This explains a natural category behind the degree-0,1 result. It does
not construct its degree-zero or degree-two analogues. Merely replacing
Hom by derived Hom, or mentioning a higher completion, is not a positive
answer without an explicit category and a minimum theorem. No such
construction was established in this investigation.

## Canonical implications

The positive categorical generalization remains open in this thread.
Two broad routes now have direct obstructions at the level of minimal
representatives: subcategories between proj and torsionless in degree zero,
and the ambient exactness pattern of ref in degree two. Intrinsic
enhancements of ref, full derived equivalence, and ordinary stable or
singularity invariants also fail the stated tests.

The Isbell interpretation is a checked conceptual description of the
successful degree-one row, not a claimed solution of the missing rows.
All obstruction proofs above are symbolic and independent of exploratory
scratch computations; no data file is evidence for these assertions.
