# Imported CE finiteness and the two-approximation method

Date: 2026-09-11T22:16:48+09:00
Agent: /root

The owner directed this session to the adjacent `subcat-research`
repository. This note imports the relevant results into the AUS-036
investigation, preserving their original `proved/agent` provenance.
Their proofs and the load-bearing exact-category criterion were checked
in this session; no owner check or publication-novelty claim is added.
The original mathematical records remain in that repository.

Subsequent refinement: the
[relative-projective construction](2026-09-11-222819-relative-projective-two-approximation-construction.md)
proves that, with extension closure and minimal choices, the finite P
below is relatively projective and Hom(P,−) is exact. The broader
covariance-only lemma here remains unchanged. Finiteness of all
relative projectives still does not follow from the presentation.

## What is already proved

Let A be a finite-dimensional algebra over any field k. In this note
use finite right A-modules, as in the source notes. Opposite algebras
give the corresponding left-module statements. Subcategories are full,
additive and closed under isomorphisms and direct summands. CE means
closed under ambient cokernels and extensions; KE is the dual notion.

**Imported theorem.** Every covariantly finite CE subcategory C of
mod A is functorially finite and has finite modules M,J∈C with

```
P(C)=add M,       I(C)=add J,       C=Cok M,       |M|=|J|.
```

Here Cok M consists of cokernels of maps between finite sums of M,
and |−| counts nonisomorphic indecomposable summands. Every object
of C has a short exact sequence from add M with kernel in C and
one into add J with cokernel in C. Thus both assertions of AUS-036,
and the equality assertion of AUS-037, hold in this CE scope.
The dual holds for contravariantly finite KE subcategories.

The result uses no representation-finiteness, radical bound, or
algebraic-closure hypothesis. It does not resolve arbitrary
functorially finite extension-closed C.

For nonzero C, Γ=End_A(M) and U=Hom_A(M,J) give an exact
equivalence C≃{}⊥_(>0)U⊆mod Γ, where U is a finite cotilting
module of injective dimension at most 2. The bound improves to 1
for image-cokernel-extension closure and to 0 for a wide category.
These bounds are over Γ, not bounds on the projective dimensions
of the original A-modules.

## The construction that survives without cokernel closure

This is the most direct input to the general AUS-036 attack. Suppose
only that C is covariantly finite. Choose left C-approximations

```
a:A→G,       b:Z→H,       Z=coker a,
q:G→Z,      d=bq,         P=G⊕H,       Γ=End_A(P).
```

For X∈C, the sequence

```
Hom_A(H,X) → Hom_A(G,X) → Hom_A(A,X) → 0
```

is exact, with maps given by precomposition with d and a. The
first approximation gives surjectivity; a map annihilating a factors
through q and then through b. In particular da=0.

The evaluation map ε_X:Hom_A(P,X)⊗_Γ P→X is an isomorphism.
To check this without assuming full faithfulness, let i_G,π_G and
i_H,π_H be the inclusions and projections for P, and put
p₀=i_G(a(1)). Given x∈X, choose g:G→X with g(a(1))=x and set

```
ψ_X(x)=(gπ_G)⊗p₀.
```

If g is replaced by g′, exactness gives g−g′=hd. Tensor balancing
by the endomorphism i_H d π_G of P makes the difference zero,
since da=0. Thus ψ_X is well-defined and ε_Xψ_X=1.
For u⊗p, the map A→P taking 1 to p factors through a, say by
w:G→P. Tensor balancing by wπ_G then gives
ψ_Xε_X(u⊗p)=(uwπ_G)⊗p₀=u⊗p. Hence ε_X is an isomorphism.

A finite Γ-presentation of Hom_A(P,X), tensored with P, now
gives X∈Cok P. Tensor–Hom adjunction also gives full faithfulness
of Hom_A(P,−) on C. Consequently every covariantly finite C,
including the general C in AUS-036, has

```
C ⊆ Cok P,
Hom_A(P,−):C→mod Γ fully faithful.
```

This P is a finite presentation generator, not a full relative
projective generator. Hom_A(P,−) is not asserted exact on C.

If C is cokernel-closed, Cok P⊆C as well. For any N∈mod A,
the evaluation ε_N:Hom_A(P,N)⊗_Γ P→N then has source in C.
Adjunction shows it is a right C-approximation. This proves the
switch from covariance to functorial finiteness in the CE theorem;
extension closure is unnecessary for this switch.

## Why CE closure gives finite relative objects

Here is the part of the source proof that actually establishes
relative finiteness, rather than just a finite ordinary cover.

For a contravariantly finite cokernel-closed C, a minimal right
approximation f:C_N→N is universal. Indeed, if fg=0 for a map
g:C′→C_N in C, its cokernel t:C_N→D belongs to C. Write
f=f′t and factor f′ through f, say f′=fv. Then fvt=f;
minimality makes vt invertible. The epic t is therefore an
isomorphism, so g=0. This proves uniqueness of factorization and
gives a right adjoint r to the inclusion C→mod A.

Put J=r(D_k A). Adjunction identifies Hom_C(−,J) with
Hom_A(−,D_k A)|_C, an exact functor on the inherited exact
structure. Thus J is relatively injective. Any embedding
X→(D_k A)^n factors as X→J^n→(D_k A)^n; the first map
is monic, and its cokernel lies in C. Hence J is an exact
injective cogenerator, and I(C)=add J.

Covariant finiteness and extension closure supply enough relative
projectives, by the standard minimal-approximation pushout argument.
Now apply Enomoto's Hom-finite self-dual exact-category criterion
to C^op with n=2. Its hypotheses hold:

- C^op is Hom-finite, skeletally small and idempotent complete;
- J is its finite projective generator;
- it has enough injectives, by enough projectives in C;
- it has categorical kernels, because C has ambient cokernels.

Categorical kernels are 1-kernels in the source's convention.
The self-dual criterion supplies a finite projective generator M
for C. Two successive deflations from add M give C⊆Cok M,
and cokernel closure gives equality. Its cotilting model gives
|M|=|J| by the usual finite cotilting summand theorem.

The same source criterion applied to C itself gives the stated
cotilting model: internal kernels exist as r(ker_A f). They need
not be ambient kernels. No preservation of higher ambient Ext
under the exact equivalence is asserted.

The checkable literature input is Haruhisa Enomoto, *Classifying
exact categories via Wakamatsu tilting*, J. Algebra 485 (2017),
1–44, DOI 10.1016/j.jalgebra.2017.04.024, arXiv:1610.07589v3.
The local catalog already contained its versioned TeX. Checked
locators in `references/items/arxiv/1610.07589v3/source/arxiv-source.tex`
are lines 980–995 (`nkernel`), 1033–1057 (`kercotilt`), and
1095–1106 (`artincase`, including the self-duality proof).
The criterion has the required arbitrary-field scope.

For the count, Aihara–Iyama, *Silting mutation in triangulated
categories*, arXiv:1009.3370v3, local source
`references/items/arxiv/1009.3370v3/source/arxiv-source.tex`,
lines 832–843, gives the Grothendieck-group basis theorem and
equal-summand-count corollary. Apply it to the classical tilting
module D_k U over Γ^op and the regular module Γ^op. This yields
|U|=|Γ|=|M|; the exact equivalence gives |U|=|J|.

## What this changes for the general attack

The two-approximation lemma provides more than the previously used
ordinary generator G: it controls presentations and gives a fully
faithful embedding using one finite module. It is therefore a new
available tool here, although it is imported prior work.

Three steps still require additional justification outside CE:
the evaluation source need not belong to C; a minimal right
approximation need not be universal; and an embedding into a
finite relative injective need not have cokernel in C. Ordinary
weak cokernels supplied by approximations are not the categorical
cokernels required by the n=2 application above.

Passing to cokernel-extension closure can destroy relative
projectivity. The five-dimensional example already proved in the
[first AUS-036 note](2026-09-11-212236-relative-projective-finiteness-and-two-layer-rigidity.md#an-explicit-failure-of-the-finite-cover-shortcut)
makes this explicit. In its stated quiver-representation convention,
take C=add(P₁⊕P₂⊕S₃⊕S₁) for the line 1→2→3 with its
length-two path zero. It is rigid and functorially finite, and
S₁ is relatively projective. Closing under cokernels introduces
S₂=coker(S₃→P₂). But 0→S₂→P₁→S₁→0 is nonsplit, so
Ext¹(S₁,S₂)≠0. Thus S₁ loses relative projectivity in the CE
closure. This is an analytical consequence of the existing example,
not a computed new counterexample to AUS-036.

The next substantive use of the imported method is to control the
exactness defect of this finite presentation embedding, or replace
the CE proof's categorical cokernels by a justified finite-length
kernel/cokernel condition. Merely adjoining missing cokernels does
not transfer the relative projective family.

## Import provenance

Primary records are in `../subcat-research/threads/ce-ke-t-structures/`:

- Claims 33–34, with Codex's note
  `notes/2026-09-06-201123-finite-ce-progenerators-and-cotilting-models.md`,
  introduced by commit `c3d2bd7da899ddbe942e8185ae888ae716b3509b`.
- The finite-cocover argument in
  `notes/2026-09-08-133006-finite-cocovers-and-ce-finiteness.md`,
  commit `a68c1bb0f2e81238b77e38260a0fe86363d4fbc8`.
- Claim 133 and Codex's note
  `notes/2026-09-11-091452-covariant-cokernel-closure-implies-functorial-finiteness.md`,
  commit `50ee8d75c9bc8900c2e2f7a8e903476ea5e07e4e`.

These source files were clean when inspected. This import does not
modify the adjacent repository or reassign ownership of its results.
No independent-agent review is claimed.

## Canonical implications

Record the CE and dual KE scope as an imported positive case of
AUS-036 over every field. Retain the general question as unresolved.
Use the two-approximation construction as a general tool while
preserving its nonexactness and membership qualifications. No new
full resolution or data output is produced by this import.
