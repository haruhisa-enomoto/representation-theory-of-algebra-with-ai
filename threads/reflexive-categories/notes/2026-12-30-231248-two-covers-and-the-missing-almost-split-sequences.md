# The first two projective covers of DA and the missing almost split sequences

Date: 2026-12-30T23:12:48+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check. No priority claim.

Let A be a finite-dimensional algebra over any field k. Write mod A for
finite right modules, D for k-duality and * for Hom into the regular
module. Fix the first two short exact sequences of a projective
resolution of the right module DA.

    e₀    0 → ΩDA  → P₀ → DA   → 0
    e₁    0 → Ω²DA → P₁ → ΩDA  → 0

Write E for the smallest Quillen exact structure on mod A containing
these two sequences. Equivalently take the intersection of all
exact structures containing them. The ordinary exact structure is an
upper bound. Every kernel–cokernel pair here is an ordinary short exact
sequence.

## Theorem

1. The E-projective objects are precisely **ref A**, with their actual
   morphisms in mod A. E is independent of the projective resolution.
2. An ordinary almost split sequence belongs to E precisely when it is
   a pushout of a pullback of **one** of e₀,e₁. The ones outside E end
   precisely at the nonprojective indecomposable reflexives, one per
   isomorphism class.
3. The following conditions are equivalent.

   * A is ref-rigid.
   * Every almost split sequence is obtained by the single pullback and
     pushout in (2).
   * E contains every exact structure whose defects have finite length.
   * E has nonsplit intersection with every nonsplit exact structure
     on mod A.

4. A has finite reflexive type iff only finitely many almost split
   sequences lie outside E. Equivalently the set of exact structures
   whose intersection with E is split is finite. In this case it is a
   Boolean lattice of size 2ʳ, where r counts the missing sequences.
   If X₁,…,Xᵣ are their end terms then

       A ⊕ X₁ ⊕ ⋯ ⊕ Xᵣ

   generates ref A additively. This counts sequences up to isomorphism.
   These tests use the ambient category mod A in arbitrary representation
   type. They give no algorithm for deciding when the list is complete.

5. Write C for the extension and summand closure of A, DA and ΩDA in
   mod A. E has enough injectives iff C is contravariantly finite.
   For ref-rigid A, E is the ordinary exact structure iff it has enough
   projectives, equivalently enough injectives. In general E is ordinary
   iff C=mod A. There are ref-rigid A with E proper over every field.

In particular the distinction between generating the almost split
sequences and generating all sequences is essential.

## 1. The defects of the two covers

Write H(X,Y) for Hom modulo projectives. For X an arbitrary right
A-module and finite Y, maps X→Y factoring through projectives are
exactly those lifting to a fixed finite projective surjection onto Y.
Thus the two contravariant defects evaluated on X are H(X,DA) and
H(X,ΩDA).

There is a natural exact sequence, also in infinite dimension,

    0 → D H(X,DA) → DDX → X** → D H(X,ΩDA) → 0.                     (1)

For the proof use DA ⊗_A X* → Hom_A(X,DA) ≅ DX. On the tensor
μ⊗f the map into DX gives μ∘f. Its cokernel is H(X,DA). To see its
kernel, tensor the presentation P₁→P₀→DA→0 with X* and use

    Pᵢ ⊗_A X* ≅ Hom_A(X,Pᵢ),

which holds since Pᵢ is finite projective. The kernel becomes the
quotient of Hom_A(X,ΩDA) by the image from Hom_A(X,P₁). Duality now
gives (1) by tensor–Hom adjunction. The middle map sends λ∈DDX to
the functional f↦(DDf)(λ)∈DDA=A. For finite X it is ordinary evaluation.

A module X in mod A is E-projective iff maps out of X lift through
the two given epimorphisms. Indeed the short exact sequences on
which Hom_A(X,−) is exact form an exact structure. This follows at
once for pullbacks, pushouts and composition of epimorphisms. For
nested submodules K⊂L⊂M, lift a map X→M/K first modulo L and then
lift the remaining difference into L. Thus composition of inflations
also holds. The two liftings and (1) prove assertion 1 about objects.

An exact structure containing a projective surjection onto T with
its kernel contains all short exact sequences ending at T by pushout
along maps from the kernel. This property of T is closed under sums
and summands and holds for all projectives. Schanuel's lemma gives
independence of the resolution.

## 2. One pullback and one pushout

Fix an ordinary almost split sequence η ending at X. If X is
E-projective then η lies outside E. Otherwise some X→DA or X→ΩDA
does not lift to the indicated projective. Pulling the corresponding
sequence back gives a nonsplit sequence ending at X. Its epimorphism
factors through the right almost split map of η. This gives a morphism
of sequences with right end 1_X. Hence η is the pushout along the
induced map of kernels. Conversely E is closed under both operations.

This also proves the test with the injective resolution of the regular
module. Dualize the statement for Aᵒᵖ, using duality of the two finite
reflexive categories by *. In this version take the first two short
exact sequences of an injective resolution of A on the right. All
almost split sequences must again be generated. The missing sequences
now **start** at the k-duals of nonprojective indecomposable left
reflexives. The order of pushout and pullback can be exchanged up to
isomorphism by the two functorialities of Ext¹.

## 3. The exact structures with split intersection

Use the classical almost split sequences in mod A, one for each
nonprojective indecomposable end term, and dually for the starts.
For the exact-structure facts we use Enomoto's
[fixed-structure theorem](https://arxiv.org/abs/2005.13381v1)
(version 1, arxiv-source.tex lines 254–266 and 728–768). Here one
only needs substructures of the ordinary exact structure. See the
[pointwise proof](../../exact-structures/notes/2026-12-16-104247-serre-classification-via-the-idempotent-completion.md#the-fixed-ambient-structure-and-its-defects)
(exact-structures, proved/agent). For admissibility and almost split
maps compare [Enomoto](https://arxiv.org/abs/1705.02163v4), version 4,
arxiv-source.tex lines 1003–1007 and 1577–1608.

The defect of an epimorphism B→Z is the cokernel of
Hom(−,B)→Hom(−,Z). Exact structures correspond in inclusion order to
Serre subcategories of the ordinary defects, with pointwise exactness.
The simple defects are the functors S_X = Hom(−,X)/rad(−,X) for
nonprojective indecomposables X. Indeed these are the defects of the
almost split sequences. Every defect F nonzero at X has S_X as a
subquotient. Use the image of a nonzero map Hom(−,X)→F and take its
simple top, since the representable has unique maximal subfunctor
rad(−,X). This radical is the image of the right almost split map so
all the relevant functors are finitely presented. Defects vanish at
projectives. These observations also exhaust the simples.

Let R be the set of missing end terms in assertion 2. A structure
intersects E only in split sequences iff **every** one of its defects
is supported on R, meaning that it vanishes on all indecomposables
outside R. Indeed common nonzero defects force a common simple
subquotient, and support at the same X likewise forces the same
simple. In particular there is a greatest structure disjoint from E
above the split structure. Its Serre subcategory consists of all
defects supported on R. The finite-length part corresponds to all
subsets of R by taking composition factors. This proves (3).

For finite R all these defects have finite length since strict
subobject inclusions strictly increase the sum of dimensions on R.
Hence the whole interval is Boolean in this case. For infinite R
it already contains all the different structures corresponding to
singletons. This proves (4). More generally the structures in this
interval with only finite-length defects and only finitely many
simple defects correspond to finite sets of nonprojective
indecomposable reflexives. Under the finite adjoining theorem these
also parametrize the compatible finite additive enlargements of proj A
inside ref A.

## 4. Enough injectives and approximation

The following description works for any finite T in place of DA⊕ΩDA.
Use C=add Filt(A⊕T), and generate E by a projective presentation
sequence ending at T. In our application use the direct sum of the two
sequences. The E-injectives form

    𝒲 = {Y in mod A | Ext¹_A(T,Y)=0} = C^⊥¹,

by the dual lifting argument of Section 1 and the long exact sequence.

First, E contains every short exact sequence ending in C. We saw
this for A and T. The set of end terms for which all such sequences
belong to E is extension-closed. Given an extension of C₂ by C₁ and
an epimorphism onto its middle, take the preimage of C₁. The two
successive inclusions, starting with the kernel, have cokernels C₁,C₂
so they are E-inflations if both Cᵢ have the property. Compose them.

In fact a monomorphism f:Y→Z is an E-inflation iff some composite

    Y → Z → V

is monic with cokernel in C. In one direction such a composite
exhibits the original sequence as a pullback along Z/Y→V/Y. In
the other direction we verify that the displayed condition itself
defines an exact structure. It is closed under pullback of sequences
by precomposing the quotient map, and under pushout by pushing both
inclusions out. For composable monomorphisms Y→Z→L with such
factorizations Y→Z→V and Z→L→U, form the pushout V ⊔_Z U.
The map from V is monic with quotient U/Z in C. The composite
from Y therefore has quotient in C by extension closure and factors
through L. For composable epimorphisms L→Z→X, let K=ker(Z→X) and
H=ker(L→Z). Put J=ker(L→X), so J/H≅K. Assume H→L and K→Z satisfy the
condition.
Push out H→L along H→J. This gives the inclusion

    J → L ⊕ K,                 j ↦ (j, image of j in K),

up to a choice of sign on K. Compose with L⊕K→L⊕Z using K→Z.
The map from J so obtained factors through J→L because the second
coordinate is induced by L→Z. Thus J→L has the required factorization.
This proves the claim, since split sequences and the generator satisfy
the condition.

Suppose E has enough injectives. For each Y choose a left minimal
E-inflation f:Y→W into an E-injective by dropping redundant direct
summands. The factorization test just proved allows these deletions.
Take g=af:Y→V with cokernel in C. Since g is an E-inflation and W
is E-injective, f=bg for some b. Thus ba is invertible by minimality.
It follows that coker f is a summand of coker g, hence in C. Given
a projective presentation 0→Y→P→Z→0, push out along f. This gives

    0 → W → C₀ → Z → 0,                 0 → P → C₀ → coker f → 0.

So C₀ is in C and C₀→Z is a right C-approximation by 𝒲=C^⊥¹.

Conversely let C be contravariantly finite. For any Y choose
0→Y→I→Z→0 with I injective. Pull back along a minimal right
C-approximation C₀→Z. It is onto since A∈C and its kernel W₀ is
in 𝒲 by the [approximation kernel argument](2026-12-30-230409-extension-generation-and-the-finite-restriction.md#2-a-construction-with-extensions).
The pullback produces

    0 → Y → W → C₀ → 0,                 0 → W₀ → W → I → 0.

The first sequence is in E and the second gives W∈𝒲. This proves
the assertion about enough injectives.

If E is ordinary, it has enough injectives and 𝒲 is the class of
ordinary injectives. Consequently each minimal right C-approximation
is a split epimorphism, so C=mod A. The converse follows from the
first paragraph about end terms. If A is ref-rigid then ordinary and
E-projectives agree, and so do the injectives since all ordinary almost
split sequences lie in E. Enough projectives or enough injectives
therefore gives every ordinary sequence by pushout or pullback.
The strict example in the [extension generation note](2026-12-30-230409-extension-generation-and-the-finite-restriction.md#4-strictness),
applied on the opposite side, gives a proper E containing every
almost split sequence. This proves (5).

## Canonical implications

Two specified short exact sequences determine all of ref A as the
projectives of the exact structure they generate. Ref-rigidity becomes
a generation test for almost split sequences, and finite reflexive
type a finiteness test for the structures having split intersection
with that generated structure. The stronger ordinary generation
test has precisely the extra approximation requirement above.
