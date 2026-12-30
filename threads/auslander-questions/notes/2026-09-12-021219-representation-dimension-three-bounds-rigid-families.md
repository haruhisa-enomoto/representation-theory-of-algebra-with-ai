# Representation dimension at most three bounds every rigid family

Date: 2026-09-12T02:12:19+09:00
Agent: /root
Status: proved/agent; the general AUS-036 target remains open

All modules are finite-dimensional right modules over finite-dimensional
algebras over an arbitrary field k. Write |M| for the number of
isomorphism classes of indecomposable direct summands of M. A full
additive summand-closed subcategory R is rigid if Ext¹_A(X,Y)=0 for
every X,Y∈R.

## The bound

**Theorem.** Let G be a finite generator of mod A and put Γ=End_A(G),
with multiplication given by composition. Suppose R is rigid and
pd_Γ Hom_A(G,X)≤1 for every X∈R. Then R has at most |G|
indecomposable isomorphism classes.

In particular, if G is a generator-cogenerator with gl.dim Γ≤3,
the bound applies to every rigid subcategory of mod A. Consequently
AUS-036 holds for all A with repdim A≤3, over every field. Both
relative families have at most |G| indecomposable isomorphism classes,
even without assuming that C is functorially finite.

Here repdim A≤3 means that such a finite generator-cogenerator exists;
the semisimple case is immediate under either usual convention for
its representation dimension. The estimate concerns the two relative
families separately and does not assert equality of their counts.

## Hom from an ordinary generator preserves rigidity

Set F=Hom_A(G,−), with its right Γ-action by precomposition, and
L=−⊗_Γ G. Replacing G by G⊕A if necessary leaves add G and |G|
unchanged. The corresponding endomorphism algebras are Morita
equivalent, and the equivalence identifies the Hom modules in the
statement, so it preserves their projective dimensions. We may
therefore assume that A is an actual direct summand of G.

Let e∈Γ project onto this summand. Then Γe identifies with
Hom_A(A,G), hence with G, as a (Γ,A)-bimodule. In particular G
is projective as a left Γ-module, so L is exact. Moreover

```text
LFM = Hom_A(G,M) ⊗_Γ Γe
    ≅ Hom_A(G,M)e
    ≅ Hom_A(A,M)
    ≅ M.
```

These identifications give the counit of L⊣F. Thus the counit is
an isomorphism and F is fully faithful on all of mod A.

For M,N∈mod A, exactness of L induces an injection

```text
Ext¹_Γ(FM,FN) → Ext¹_A(M,N).
```

To check injectivity, take an extension
0→FN→Z→FM→0. Applying L gives an A-extension
0→N→LZ→M→0. In the unit diagram

```text
0 → FN →  Z   → FM → 0
    ║     ↓      ║
0 → FN → F LZ → FM → 0,
```

the bottom row is exact: F is left exact, and surjectivity on
the right follows from the top row and naturality of the unit.
The end units are isomorphisms because the counit is an
isomorphism. Hence the middle unit is also an isomorphism.
If the A-extension splits, applying F therefore splits the
original Γ-extension. This proves the injection. More precisely,
its image consists of the A-extensions that remain exact under F.

It follows that FM is rigid whenever M is rigid. Full faithfulness
also preserves and reflects indecomposability and isomorphism,
so |FM|=|M|. Notice the role of the ordinary generator hypothesis:
it makes L exact. The relatively projective P obtained by the
earlier two-approximation construction need not have this property;
its [Tor–Ext defect](2026-09-11-224553-hom-images-preserve-approximations-but-not-extensions.md)
does not contradict this lemma.

## Why representation dimension three gives projective dimension one

Suppose now that G is also a cogenerator and gl.dim Γ≤3. Every
M has an injective copresentation 0→M→I⁰→I¹ with both I⁰,I¹
in add G. Applying the left exact functor F gives an exact sequence

```text
0 → FM → FI⁰ → FI¹ → C_M → 0.
```

Both FI⁰ and FI¹ are projective Γ-modules. Thus FM is a second
syzygy. Dimension shifting gives, for every Γ-module V,

```text
Ext²_Γ(FM,V) ≅ Ext⁴_Γ(C_M,V) = 0.
```

Therefore pd_Γ FM≤1. This argument uses only left exactness of F;
it does not assert exactness on arbitrary short exact sequences.

## The partial-tilting summand count over every field

Let T be any finite Γ-module with pd T≤1 and Ext¹_Γ(T,T)=0.
Choose a k-basis of Ext¹_Γ(T,Γ), of size a, and form the universal
extension whose a components are that basis:

```text
0 → Γ → E → T^a → 0.
```

Then pd E≤1. The connecting map Hom_Γ(T,T^a)→Ext¹_Γ(T,Γ)
is onto, since its values on the coordinate inclusions include
the chosen basis. The long exact sequences give

```text
Ext¹_Γ(T,E)=0,
Ext¹_Γ(E,T)=0,
Ext¹_Γ(E,E)=0.
```

Hence U=T⊕E is a classical tilting module: it has projective
dimension at most one, no positive self-extensions, and the
displayed sequence coresolves Γ by objects in add U. This also
covers a=0 by taking E=Γ.

Miyashita's tilting Grothendieck-group theorem for Artinian algebras
implies that End_Γ(U) and Γ have the same number of simple
isomorphism classes. Since add U is equivalent to the projectives
over End_Γ(U), this number is |U|. It follows that

```text
|T| ≤ |U| = number of simple Γ-modules.
```

The argument uses no algebraic-closure or splitness hypothesis.
Taking T=FM for a finite direct sum of distinct objects of R gives
|M|≤|G|. If R had more than |G| indecomposable classes, choosing
|G|+1 of them would contradict this bound. This proves the theorem.

For any C in AUS-036, the subcategories P(C) and I(C) are rigid
by their definitions using ambient Ext¹. Applying the bound to
each proves the stated relative finiteness. The argument does
not need Claim 37 or any approximation property of these families.

## Source audit and provenance

The universal-extension construction and the every-field summand
argument were already written by Agent claude in the
[Gorenstein-symmetry note](../../gorenstein-symmetry-proof/notes/2026-07-24-110711-gsc-holds-at-injective-dimension-one.md).
They were rechecked here, and the generator Hom argument and
AUS-036 application were proved above. This note has proved/agent
status; no owner check, independent review, or novelty is claimed.

The load-bearing literature input is Yoichi Miyashita, *Tilting
Modules of Finite Projective Dimension*, Mathematische Zeitschrift
193 (1986), 113–146. His Theorem 1.19 and Corollary 1 identify
the Grothendieck groups and simple counts for tilting over Artinian
algebras. Corollary 2's proof states the resulting indecomposable
summand count explicitly. His left-module convention is transported
to the opposite algebra for the right modules here.

- Benson original:
  `[local literature archive: mi/miyashita/tilting-modules-of-finite-projective-dimension.pdf]`.
- Existing repository derivative:
  `references/derived/text/miyashita-tilting-finite-pd.txt`,
  definition at lines 14–30; theorem and corollaries at lines
  457–487, PDF page 12, printed page 124.
- The load-bearing theorem and count were visually checked against
  the existing reusable image
  `references/derived/pages/miyashita-tilting-finite-pd/tilting-modules-of-finite-projective-dimension_p12.png`.

Bongartz's *Tilted algebras*, Lecture Notes in Mathematics 903
(1981), 26–38, gives the classical completion, but its standing
algebraically closed hypothesis is not used as evidence for the
every-field scope here. The proof above supplies that extension
directly, as in the cited Gorenstein-symmetry note. The local
Miyashita catalog entry's incorrect title was corrected from the
published first-page identity and refreshed with the repository
metadata helper.

## The boundary at representation dimension four

The fixed 15-dimensional Beilinson algebra B in
[Claim 28's evidence](2026-09-11-213816-beilinson-rigid-approximations-and-unbounded-finite-counts.md)
has arbitrarily large finite pairwise Ext¹-orthogonal families
over every field. The theorem therefore independently gives
repdim B≥4.

In fact repdim B=4. The [checked Oppermann source](../SOURCES.md#op-and-ri-quotient-counterexamples-and-surviving-questions)
is Steffen Oppermann, *Lower bounds for Auslander's representation
dimension*, Duke Mathematical Journal 148 (2009), 211–249,
DOI 10.1215/00127094-2009-025. In its author manuscript,
Example 7.3 gives the lower bound min(l+1,n+1) for the l-level
n-arrow commutativity algebra, and Example A.8, credited to Iyama,
gives the upper bound l+1. The case l=n=3 is B, up to the harmless
opposite-algebra convention.

The existing derivative
`references/derived/text/oppermann-lower-bounds-representation-dimension-2009.txt`
has these statements at lines 1563–1599 and 2032–2059. Their
presentations and bounds were visually checked on PDF pages 27
and 34, rendered with `tools/render_pdf_pages.py` into
`references/derived/pages/oppermann-repdim-beilinson/` and registered
with the repository metadata helper. No source original was changed.

Thus a uniform bound on rigid summands already fails at
representation dimension four. This does not show failure of
AUS-036 there: the infinite Beilinson family lacks the required
contravariant finiteness. If only gl.dim End_A(G)≤4 is known,
the copresentation gives pd FM≤2, and Ext¹-rigidity does not
supply the positive self-extension vanishing needed for tilting.
This is the precise limit of the present proof.

## Canonical implications

- Add Claim 40: the generator-Hom projective-dimension-one bound,
  and its consequence for every algebra with repdim≤3.
- A counterexample to AUS-036 over any field must have repdim≥4.
- Claim 27's explicit numerical bounds remain useful; this note
  supplies a different ambient-algebra criterion.
- The full-resolution campaign remains active and unresolved.
  No numerical computation or data output supports this proof.
